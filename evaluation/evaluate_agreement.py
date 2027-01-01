"""STATIC gestures: does asking the SVM and the rules together help?

    .venv\\Scripts\\python.exe evaluation/evaluate_agreement.py [--leave-out u10] [--figure]

Each person is tested in turn with that person left out of the training (u99 and u01 are only used for
training). The SVM is trained on the stable frames of the others, "no gesture" included; the rules keep
their default thresholds, as in the live check. Three methods answer the same frames:
    svm      the SVM alone
    rules    the rules alone
    agree    the SVM and the rules must give the same name, otherwise "no gesture"
             (runtime/frame_analyzer.py, agree_with)
A clip gets the answer of most of its stable frames. Two numbers:
    false names   "no gesture" clips that get the name of a gesture (lower is better)
    right         clips of a gesture that get their own name (higher is better)
Both are printed with every answer counted and with only the answers the command filter would accept
(confidence at least command_filter.CONF_ON). --figure draws docs/figures/fig_agreement.png.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import argparse
import warnings

import numpy as np

import command_filter as cf
import dataset_loader as dl
import frame_analyzer as fa
import static_classifier as sc
import static_rules as sr

METHODS = ("svm", "rules", "agree")
NAMES = {"svm": "SVM only", "rules": "Rules only", "agree": "Both must agree"}
NONE = "no_gesture"
FIGURE = pathlib.Path(__file__).resolve().parents[1] / "docs" / "figures" / "fig_agreement.png"


def answers(svm, rules, Q):
    """{method: (labels, confidences)} for normalised frames Q."""
    agree = fa.FrameAnalyzer(svm, agree_with=rules)      # the same code as the live check
    return {"svm": svm.predict_with_confidence(Q), "rules": rules.predict_with_confidence(Q),
            "agree": agree._classify(Q)}


def majority(labels):
    names, counts = np.unique(labels.astype(str), return_counts=True)
    return names[counts.argmax()]


def clip_results(test, labels, conf, threshold):
    """(false names, no_gesture clips, right, gesture clips) of one person for one method."""
    labels = np.where(conf >= threshold, labels, NONE)
    groups = sc.clip_groups(test)
    false = none = right = gestures = 0
    for g in np.unique(groups):
        m = groups == g
        true, said = test.y[m][0], majority(labels[m])
        if true == NONE:
            none += 1
            false += said != NONE
        else:
            gestures += 1
            right += said == true
    return np.array([false, none, right, gestures])


def share(part, whole):
    return f"{part:>4} of {whole:<4} {100 * part / whole:5.1f}%" if whole else "   -"


def figure(totals, path=FIGURE):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.4))
    panels = (("Clips with no gesture that got a gesture name\n(lower is better)", 0, 1),
              ("Clips of a gesture that got the right name\n(higher is better)", 2, 3))
    for ax, (title, part, whole) in zip(axes, panels):
        values = [100 * totals[m][part] / totals[m][whole] for m in METHODS]
        bars = ax.bar(range(len(METHODS)), values, width=0.5, color="#257de0")
        ax.bar_label(bars, labels=[f"{v:.0f}%\n{totals[m][part]} of {totals[m][whole]}"
                                   for v, m in zip(values, METHODS)], padding=3, fontsize=8, color="#191919")
        ax.set_xticks(range(len(METHODS)), [NAMES[m] for m in METHODS], fontsize=9)
        ax.set_title(title, fontsize=9.5, color="#191919")
        ax.set_ylim(0, 118)
        ax.set_yticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)], fontsize=8)
        ax.tick_params(length=0, colors="#666666")
        ax.grid(axis="y", color="#e6e6e6", linewidth=0.8)
        ax.set_axisbelow(True)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color("#bbbbbb")
    fig.tight_layout(w_pad=3)
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--leave-out", nargs="*", default=[], help="user ids that are not used at all")
    p.add_argument("--figure", action="store_true", help="draw the bar chart")
    args = p.parse_args()
    warnings.filterwarnings("ignore")

    ds, _ = dl.load_static()
    ds = ds.select(~np.isin(ds.user, args.leave_out))
    Q = ds.X.reshape(-1, 21, 3)
    users = sorted(set(ds.user.tolist()) - set(sc.TRAIN_ONLY))
    thresholds = (0.0, cf.CONF_ON)
    totals = {(t, m): np.zeros(4, int) for t in thresholds for m in METHODS}
    per_user = []

    for u in users:
        train, test = ds.select(ds.user != u), ds.user == u
        svm = sc.StaticClassifier().fit(train.X.reshape(-1, 21, 3), train.y, sc.clip_groups(train))
        got = answers(svm, sr.StaticRules(), Q[test])
        row = {}
        for m in METHODS:
            for t in thresholds:
                row[t, m] = clip_results(ds.select(test), *got[m], t)
                totals[t, m] += row[t, m]
        per_user.append((u, row))

    print(f"Agreement check: {len(ds)} stable frames; tested one at a time: {', '.join(users)}; "
          f"only trained on: {', '.join(sc.TRAIN_ONLY)}; not used: {', '.join(args.leave_out) or '-'}\n")
    for t in thresholds:
        title = "every answer counted" if not t else f"only answers with confidence >= {t} (what can become a command)"
        print(f"--- {title}")
        print(f"{'method':<18}{'false names (no_gesture clips)':<34}{'right (gesture clips)'}")
        for m in METHODS:
            false, none, right, gestures = totals[t, m]
            print(f"{NAMES[m]:<18}{share(false, none):<34}{share(right, gestures)}")
        print()

    t = cf.CONF_ON
    print(f"Per person, confidence >= {t}: false names / right")
    print(f"{'person':<8}" + "".join(f"{NAMES[m]:<30}" for m in METHODS))
    for u, row in per_user:
        cells = [f"{r[0]}/{r[1]} false, {r[2]}/{r[3]} right" for r in (row[t, m] for m in METHODS)]
        print(f"{u:<8}" + "".join(f"{c:<30}" for c in cells))

    if args.figure:
        figure({m: totals[cf.CONF_ON, m] for m in METHODS})
        print(f"\nFigure: {FIGURE.relative_to(FIGURE.parents[2]).as_posix()}")


if __name__ == "__main__":
    main()
