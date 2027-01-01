"""STATIC gestures (hand poses), SVM: train and evaluate the classifier (report section 4.6).

    .venv\\Scripts\\python.exe recognition/static_classifier.py

The model is an SVM with an RBF kernel on the 63 normalised landmark numbers, after
standardising every number (zero mean, unit spread, learned on the training rows only).

How a result is measured (this matters more than the model):
  - The unit of evaluation is the CLIP or the USER, never the frame. Frames of one clip are
    nearly identical; if some of them were in the training part and others in the test part,
    the test would only check memory and the accuracy would look far too good.
  - Within one person: StratifiedGroupKFold where all frames of a clip stay together.
  - Across people: train on some users and test on others (leave_one_user_out), which is the
    question of experiment E5.

What main() prints: tests 1 and 2 use only the pilot person u99, test 3 labels the frames of the other
user ids, and test 4 compares the SVM with template matching, also with each person left out. The
numbers of tests 1 to 3 say nothing about new users. The rules for the same task are in
static_rules.py.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import sys
import warnings

import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

import dataset_loader as dl
import static_features as sf


def make_model(C=1.0, gamma="scale"):
    """Standardise, then an RBF SVM."""
    return make_pipeline(StandardScaler(), SVC(kernel="rbf", C=C, gamma=gamma))


MAX_SEED_TRIES = 20


def calibration_folds(Q, y, groups, n_splits, seed):
    """Held-out parts (whole clips) for the confidence calibration, such that every training part
    contains every class. Tries the next seeds, then fewer parts; prints a warning when it has to.

    StratifiedGroupKFold does not guarantee that the clips of a class are spread over the parts, and
    which split a seed gives depends on the scikit-learn version. If all clips of a class land in one
    held-out part, the calibration never sees that class and it is silently never predicted. The warning
    goes to stderr with print, not warnings.warn, because callers may silence warnings around fit."""
    classes = set(y.tolist())
    k_max = min(n_splits, len(set(groups.tolist())))
    for k in range(k_max, 1, -1):
        for s in range(seed, seed + MAX_SEED_TRIES):
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)   # few clips per class: uneven folds are expected
                cv = list(StratifiedGroupKFold(n_splits=k, shuffle=True, random_state=s).split(Q, y, groups))
            if all(set(y[tr].tolist()) == classes for tr, _ in cv):
                if (k, s) != (k_max, seed):
                    print(f"WARNING StaticClassifier: with seed {seed} and {k_max} calibration parts a training part had "
                          f"no example of some class; using seed {s} and {k} parts instead", file=sys.stderr)
                return cv
    few = sorted(g for g in classes if len(set(groups[y == g].tolist())) < 2)
    raise ValueError(f"StaticClassifier: no calibration split puts every class in every training part; "
                     f"classes with fewer than 2 clips: {few or 'none (try more clips per class)'}")


class StaticClassifier:
    """SVM on a chosen feature set of normalised landmarks, with a confidence for every prediction.

    Same interface as static_rules.StaticRules, so experiment E1 and the live system can use either:
        fit(Q, y, groups=None), predict(Q), predict_with_confidence(Q)    Q: normalised landmarks (N, 21, 3)

    features : a name from static_features.FEATURE_SETS ("raw63", "invariant", "invariant+orient").
    augment  : add `copies` randomly turned versions (up to +-max_deg) of the training frames of the
               gestures whose meaning does not depend on orientation (static_features.augment_rotation).
    Confidence = the largest class probability. The probabilities come from sigmoid (Platt) calibration
    of the SVM scores on held-out parts of the training data (CalibratedClassifierCV, one SVM trained on
    all data, ensemble=False). Pass groups (one clip id per frame) so that the held-out parts are whole
    clips: frames of one clip are nearly identical, and splitting by frame makes the probabilities far
    too confident. The label is the class with the largest probability, so label and confidence agree.
    """

    def __init__(self, features="invariant+orient", augment=False, copies=3, max_deg=90.0,
                 C=1.0, gamma="scale", use_z=True, calib_splits=3, seed=0):
        self.features, self.augment, self.copies, self.max_deg = features, augment, copies, max_deg
        self.C, self.gamma, self.use_z = C, gamma, use_z
        self.calib_splits, self.seed = calib_splits, seed

    def _X(self, Q):
        return sf.compute(Q, self.features, self.use_z)

    def fit(self, Q, y, groups=None):
        Q, y = np.asarray(Q, dtype=np.float64), np.asarray(y)
        if groups is not None:
            groups = np.asarray(groups)
        if self.augment:
            Q, src = sf.augment_rotation(Q, y, self.copies, self.max_deg, seed=self.seed)
            y = y[src]
            if groups is not None:
                groups = groups[src]      # a turned copy stays in the clip it came from
        if groups is not None:
            cv = calibration_folds(Q, y, groups, self.calib_splits, self.seed)
        else:
            cv = StratifiedKFold(n_splits=self.calib_splits, shuffle=True, random_state=self.seed)
        self.model = CalibratedClassifierCV(make_model(self.C, self.gamma), method="sigmoid",
                                            cv=cv, ensemble=False).fit(self._X(Q), y)
        self.classes_ = self.model.classes_
        return self

    def predict_with_confidence(self, Q):
        Q = np.asarray(Q, dtype=np.float64)
        single = Q.ndim == 2
        P = self.model.predict_proba(self._X(Q[None] if single else Q))
        labels, conf = self.classes_[P.argmax(axis=1)], P.max(axis=1)
        return (labels[0], float(conf[0])) if single else (labels, conf)

    def predict(self, Q):
        return self.predict_with_confidence(Q)[0]


class TemplateMatcher:
    """One average hand per gesture; the closest average wins (template matching, L7, slide 38).

    The numbers are standardised on the training rows, as for the SVM. The ratio test (L8, slide 14):
    ratio = distance to the best template / distance to the second best. A ratio near 1 means that
    two gestures fit about equally well, so the answer is unsure."""

    def fit(self, X, y):
        self.scaler = StandardScaler().fit(X)
        Z, y = self.scaler.transform(X), np.asarray(y)
        self.classes_ = np.unique(y)
        self.templates = np.array([Z[y == c].mean(axis=0) for c in self.classes_])
        return self

    def predict_with_ratio(self, X):
        d = np.linalg.norm(self.scaler.transform(X)[:, None, :] - self.templates[None], axis=2)
        two = np.sort(d, axis=1)[:, :2]
        return self.classes_[d.argmin(axis=1)], two[:, 0] / two[:, 1]

    def predict(self, X):
        return self.predict_with_ratio(X)[0]


TRAIN_ONLY = ("u99", "u01")   # pilot and the same hand: never tested, only trained on


def compare_svm_and_templates(ds_all, pilot, seed=0):
    """Change 10: the SVM and template matching on the same frames and the same splits.

    Two tests: clip-level cross-validation inside u99 (the same folds as test 1 in main), and each
    person in turn left out of the training (u99 and u01 are only trained on). Returns a list of
    (test, SVM right, template matching right, frames, ratios of the right and of the wrong frames)."""
    folds = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=seed).split(pilot.X, pilot.y, clip_groups(pilot))
    tests = {"inside u99, clips": [(pilot.select(tr), pilot.select(te)) for tr, te in folds],
             "one person left out": [(ds_all.select(ds_all.user != u), ds_all.select(ds_all.user == u))
                                     for u in sorted(set(ds_all.user.tolist())) if u not in TRAIN_ONLY]}
    rows = []
    for test, splits in tests.items():
        svm_right = tm_right = frames = 0
        good, bad = [], []
        for train, held in splits:
            svm_right += int(np.sum(make_model().fit(train.X, train.y).predict(held.X) == held.y))
            pred, ratio = TemplateMatcher().fit(train.X, train.y).predict_with_ratio(held.X)
            ok = pred == held.y
            tm_right, frames = tm_right + int(ok.sum()), frames + len(held)
            good.extend(ratio[ok])
            bad.extend(ratio[~ok])
        rows.append((test, svm_right, tm_right, frames, np.array(good), np.array(bad)))
    return rows


def clip_groups(ds):
    """One group id per clip (file and clip number), so a clip is never split."""
    return np.array([f"{f}#{c}" for f, c in zip(ds.file, ds.clip)])


def evaluate_clip_cv(ds, n_splits=5, seed=0, C=1.0, gamma="scale"):
    """Cross-validation over clips of the given data. Returns (accuracy, true labels, predicted)."""
    groups = clip_groups(ds)
    cv = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    truth, pred = [], []
    for tr, te in cv.split(ds.X, ds.y, groups):
        model = make_model(C, gamma).fit(ds.X[tr], ds.y[tr])
        truth.extend(ds.y[te])
        pred.extend(model.predict(ds.X[te]))
    truth, pred = np.array(truth), np.array(pred)
    return float(np.mean(truth == pred)), truth, pred


def evaluate_leave_one_user_out(ds, C=1.0, gamma="scale"):
    """Train on all users but one, test on that one (experiment E5).

    Returns a list of (user, accuracy, number of test rows). A user whose gestures are not
    all present in the training users is reported with a warning, because the model cannot
    predict a class it never saw.
    """
    results = []
    for user, train, test in dl.leave_one_user_out(ds):
        unseen = set(test.y.tolist()) - set(train.y.tolist())
        if unseen:
            warnings.warn(f"user {user}: gesture(s) {sorted(unseen)} are in no other user's data")
        if len(set(train.y.tolist())) < 2:
            continue
        model = make_model(C, gamma).fit(train.X, train.y)
        results.append((user, float(np.mean(model.predict(test.X) == test.y)), len(test)))
    return results


def print_confusion(truth, pred):
    labels = sorted(set(truth.tolist()) | set(pred.tolist()))
    cm = confusion_matrix(truth, pred, labels=labels)
    header = "true / predicted"
    # Recall: share of the true frames of a class that were found (row).
    # Precision: share of the frames predicted as a class that were right (column) (L8, slide 25).
    print(f"{header:<18}" + "".join(f"{l:>12}" for l in labels) + "   recall  precision")
    for i, l in enumerate(labels):
        total, predicted = cm[i].sum(), cm[:, i].sum()
        rec = cm[i, i] / total if total else float("nan")
        prec = cm[i, i] / predicted if predicted else float("nan")
        print(f"{l:<18}" + "".join(f"{n:>12}" for n in cm[i]) + f"   {rec * 100:5.1f}%  {prec * 100:8.1f}%")


def main():
    ds_all, _ = dl.load_static()
    users = sorted(set(ds_all.user.tolist()))
    print(f"Data: {len(ds_all)} stable frames from users {users}")

    # One person, four gestures: the only complete set at the moment.
    pilot = ds_all.select(ds_all.user == "u99")
    classes = sorted(set(pilot.y.tolist()))
    clips = len(set(clip_groups(pilot).tolist()))
    print(f"\n1) Clip-level cross-validation inside user u99: {len(pilot)} frames, {clips} clips, classes {classes}")
    acc, truth, pred = evaluate_clip_cv(pilot, n_splits=5)
    print(f"   accuracy {acc * 100:.1f}% (frames of a clip never in both training and test)")
    print_confusion(truth, pred)

    print("\n2) Same test with other feature choices (still one person, exploratory):")
    print(f"   {'features':<34} {'accuracy':>9}")
    for smooth in (True, False):
        for keep_z in (True, False):
            d, _ = dl.load_static(users=["u99"], smooth=smooth, keep_z=keep_z)
            a, _, _ = evaluate_clip_cv(d, n_splits=5)
            name = f"{'smoothed' if smooth else 'raw'}, {'x y z' if keep_z else 'x y only'}"
            print(f"   {name:<34} {a * 100:>8.1f}%")

    # A small look across user ids: train on u99, see how u01's open palm frames are labelled.
    # (Both ids are the same person's hand, so this is a test across sessions.)
    other = [u for u in users if u != "u99"]
    if other:
        print(f"\n3) Train on all u99 frames, then label the frames of {other} (only gestures they have):")
        model = make_model().fit(pilot.X, pilot.y)
        for u in other:
            sub = ds_all.select(ds_all.user == u)
            p = model.predict(sub.X)
            for g in sorted(set(sub.y.tolist())):
                m = sub.y == g
                labels, counts = np.unique(p[m], return_counts=True)
                share = ", ".join(f"{l} {c}" for l, c in zip(labels, counts))
                print(f"   {u} {g}: {m.sum()} frames -> {share}  (correct {np.mean(p[m] == g) * 100:.0f}%)")
        print("   This is recall for one gesture of another user id; check who recorded it before calling it a test\n"
              "   across people (u01 and u99 are the same person's hand). It says nothing about wrong detections.")
    else:
        print("\n3) No second user yet, so the cross-user test cannot be run.")

    print("\n4) SVM and template matching on the same frames and splits (change 10). Ratio = distance to the\n"
          "   best template / to the second best (L8, slide 14); near 1 means two gestures fit about equally well.")
    print(f"   {'test':<22} {'frames':>7} {'SVM right':>16} {'template matching':>18}   median ratio, right / wrong frames")
    for test, svm_right, tm_right, frames, good, bad in compare_svm_and_templates(ds_all, pilot):
        med = lambda r: f"{np.median(r):.2f} ({len(r)})" if len(r) else "- (0)"
        share = lambda n: f"{n} ({n / frames * 100:.1f}%)"
        print(f"   {test:<22} {frames:>7} {share(svm_right):>16} {share(tm_right):>18}"
              f"   {med(good)} / {med(bad)}")
    print(f"   'one person left out' tests each person not in {list(TRAIN_ONLY)} in turn; those two are only trained on.")


if __name__ == "__main__":
    main()
