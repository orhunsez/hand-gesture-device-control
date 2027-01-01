"""Checks for static_rules.py and static_classifier.StaticClassifier on made-up hands.

    .venv\\Scripts\\python.exe tests/test_static_classifiers.py

make_hand() (synthetic_hand.py) builds a simple 3D hand skeleton in normalised units (wrist at the origin, hand size 1,
y down). A bent finger curls towards the camera (negative z) and back down, as in a real fist, so
its picture-plane projection is short. This lets the rules be checked on all five gestures,
including point, which has not been recorded yet.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import numpy as np

import static_features as sf
import static_rules as sr
import static_classifier as sc
from synthetic_hand import SHAPES, make_hand


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        raise SystemExit(1)


# ---------------------------------------------------------------- rules, default thresholds
rules = sr.StaticRules()
for g, kw in SHAPES.items():
    label, conf = rules.predict_with_confidence(make_hand(**kw))
    check(f"rules: {g} recognised (confidence {conf:.2f})", label == g and 0.5 <= conf <= 1.0)

for g in ("open_palm", "fist", "point"):
    labels = rules.predict(np.stack([make_hand(**SHAPES[g], tilt_deg=a) for a in (-75, -40, 40, 75)]))
    check(f"rules: {g} still recognised when the hand is tilted by up to 75 degrees", (labels == g).all())

check("rules: thumb tilted 30 degrees from vertical is still thumb up",
      rules.predict(make_hand(fingers="10000", thumb_up_angle=30)) == "thumb_up")
check("rules: thumb pointing sideways is no gesture",
      rules.predict(make_hand(fingers="10000", thumb_up_angle=90)) == "no_gesture")
check("rules: two fingers (not in the gesture set) is no gesture",
      rules.predict(make_hand(fingers="01100")) == "no_gesture")
check("rules: point with the thumb out is still point", rules.predict(make_hand(fingers="11000")) == "point")
check("rules: open palm with the thumb held in is still open palm",
      rules.predict(make_hand(fingers="01111")) == "open_palm")

batch = np.stack([make_hand(**SHAPES["fist"]), np.full((21, 3), np.nan), make_hand(**SHAPES["open_palm"])])
labels, conf = rules.predict_with_confidence(batch)
check("rules: a frame without a hand is no gesture with confidence 0",
      labels[1] == "no_gesture" and conf[1] == 0.0 and labels[0] == "fist" and labels[2] == "open_palm")
check("rules: confidences lie in 0..1", np.all((conf >= 0) & (conf <= 1)))
check("rules: classes_ lists the five gestures and no_gesture",
      sorted(rules.classes_.tolist()) == sorted(list(SHAPES) + ["no_gesture"]))

# ---------------------------------------------------------------- rules, fitted thresholds
train_Q, train_y = [], []
for g, kw in SHAPES.items():
    if g == "point":
        continue                                   # like the real data: no point recordings
    for _ in range(30):
        train_Q.append(make_hand(**kw, noise=0.02))
        train_y.append(g)
train_Q, train_y = np.stack(train_Q), np.array(train_y)
fitted = sr.StaticRules().fit(train_Q, train_y)
M = sr.finger_measures(train_Q)
ext = M[train_y == "open_palm"]
fist = M[train_y == "fist"]
check("fit: every threshold lies between the extended and the bent frames",
      np.all((fitted.thr > np.minimum(ext.max(0), fist.max(0))) & (fitted.thr < np.maximum(ext.min(0), fist.min(0)))))
check("fit: the fitted rules recognise the training gestures",
      np.mean(fitted.predict(train_Q) == train_y) == 1.0)
check("fit: point (absent from training) is still recognised", fitted.predict(make_hand(**SHAPES["point"])) == "point")
thumb_in = np.stack([make_hand(fingers="01111") if g == "open_palm" else q for q, g in zip(train_Q, train_y)])
check("fit: the thumb of the open palms does not move the thumb threshold",
      np.isclose(sr.StaticRules().fit(thumb_in, train_y).thr[0], fitted.thr[0]))
only_fists = sr.StaticRules().fit(train_Q[train_y == "fist"], train_y[train_y == "fist"])
check("fit: a finger seen in only one state keeps its default threshold", np.allclose(only_fists.thr, sr.DEFAULT_THR))
with_unknown = sr.StaticRules().fit(np.concatenate([train_Q, train_Q[:5]]),
                                       np.concatenate([train_y, ["no_gesture"] * 5]))
check("fit: frames with labels outside the templates are ignored", np.allclose(with_unknown.thr, fitted.thr))

# ---------------------------------------------------------------- StaticClassifier interface
groups = np.repeat(np.arange(len(train_y) // 5), 5)          # 5 frames per made-up "clip"
for kw in (dict(features="raw63"), dict(features="invariant+orient", augment=True)):
    svm = sc.StaticClassifier(**kw).fit(train_Q, train_y, groups=groups)
    labels, conf = svm.predict_with_confidence(train_Q)
    check(f"svm {kw}: labels from the training classes, confidence in 0..1",
          set(labels.tolist()) <= set(train_y.tolist()) and np.all((conf >= 0) & (conf <= 1)))
    check(f"svm {kw}: recognises its training frames", np.mean(labels == train_y) > 0.95)
one_label, one_conf = svm.predict_with_confidence(train_Q[0])
check("svm: one frame in, one label and one number out", isinstance(one_conf, float) and one_label == train_y[0])
P = svm.model.predict_proba(sf.compute(train_Q, "invariant+orient"))
check("svm: label is the class with the largest probability",
      np.array_equal(svm.classes_[P.argmax(1)], svm.predict(train_Q)) and np.allclose(P.max(1), conf))
sc.StaticClassifier().fit(train_Q, train_y)
check("svm: also trains without clip groups", True)

# ---------------------------------------------------------------- template matching and the ratio test
X = np.array([[0.0, 0.0], [0.2, 0.0], [4.0, 0.0], [4.2, 0.0]])
tm = sc.TemplateMatcher().fit(X, np.array(["fist", "fist", "point", "point"]))
pred, ratio = tm.predict_with_ratio(np.array([[0.1, 0.0], [4.1, 0.0], [2.1, 0.0]]))
check("templates: one average per gesture, the closest wins", list(pred[:2]) == ["fist", "point"])
check("templates: ratio is small on a template and 1 halfway between two", ratio[0] < 0.01 and abs(ratio[2] - 1) < 1e-9)

print("\nAll checks passed.")
