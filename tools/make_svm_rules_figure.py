"""Figure for report section 4.6: what the SVMs and the rules look at -> docs/figures/fig_svm_rules.png

    .venv\\Scripts\\python.exe tools/make_svm_rules_figure.py

An illustration, not a result. Each panel shows only one or two of the numbers, so that it can be drawn:
    (a) bend of the index and of the middle finger: fist, open palm, point
    (b) thumb stretched out and thumb pointing up or down: fist, thumb up, thumb down
    (c) sideways path of the palm: swipe left, swipe right and movements that are no swipe
In (a) and (b) the boundary is that of a small SVM trained on the two numbers of the panel. The real
classifiers use more numbers (recognition/static_classifier.py, recognition/dynamic_classifier.py).
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D

import dataset_loader as dl
import dynamic_classifier as dc
import static_classifier as sc
import static_features as sf
import static_rules as sr

OUT = pathlib.Path(__file__).resolve().parents[1] / "docs" / "figures" / "fig_svm_rules.png"
INK, GREY = "#191919", "#666666"
BLUE, ORANGE, AQUA, YELLOW, MAGENTA = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
VIOLET, GREEN = "#6a4ce2", "#008a17"
LEFT_OUT = "u10"      # clips that are only on one computer


def tidy(ax):
    ax.tick_params(length=0, colors=GREY, labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def boundary_panel(ax, X, y, poses, xlim, ylim):
    """Points of the poses, the regions of a small SVM on these two numbers, and one name per pose."""
    names = [name for name, *_ in poses]
    keep = np.isin(y, names)
    X, y = X[keep], y[keep]
    model = sc.make_model().fit(X, y)
    gx, gy = np.meshgrid(np.linspace(*xlim, 400), np.linspace(*ylim, 400))
    region = np.vectorize(names.index)(model.predict(np.column_stack([gx.ravel(), gy.ravel()]))).reshape(gx.shape)
    ax.contourf(gx, gy, region, levels=[-0.5, 0.5, 1.5, 2.5], cmap=ListedColormap([p[2] for p in poses]), alpha=0.13)
    ax.contour(gx, gy, region, levels=[0.5, 1.5], colors=INK, linewidths=1.3)
    for name, label, colour, marker, offset in poses:
        points = X[y == name][::6]                           # every 6th frame, so the dots stay apart
        ax.scatter(*points.T, s=18, c=colour, marker=marker, edgecolors="white", linewidths=0.4)
        ax.annotate(label, np.median(points, axis=0), xytext=offset, textcoords="offset points", ha="center",
                    fontsize=9.5, fontweight="bold", color=INK, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85))
    ax.set_xlim(*xlim), ax.set_ylim(*ylim)
    tidy(ax)


def rule_line(line, value):
    line(value, color=GREY, linestyle=(0, (5, 3)), linewidth=1.3)


def swipe_paths(clips):
    """{"swipe_left": [...], "swipe_right": [...], "none": [...]} sideways paths of 16 points, hand sizes."""
    paths = {"swipe_left": [], "swipe_right": [], "none": []}
    for clip in clips:
        if clip["gesture"] not in dc.SWIPES + ("no_gesture",):
            continue
        r = dc.analyze(clip)
        if clip["gesture"] == "no_gesture":
            paths["none"] += [dc.features(r, a, b)[:dc.POINTS] for a, b in dc.movements(r)]
            continue
        truth = dc.true_interval(r)
        if truth is None:
            continue
        frames = np.flatnonzero((r["t"] >= truth[0]) & (r["t"] <= truth[1]))
        if r["present"][frames].sum() >= 3:
            paths[clip["gesture"]].append(dc.features(r, frames[0], frames[-1])[:dc.POINTS])
    return paths


def main():
    warnings.filterwarnings("ignore")
    ds, _ = dl.load_static()
    ds = ds.select(ds.user != LEFT_OUT)
    Q = ds.X.reshape(-1, 21, 3)
    measures = sr.finger_measures(Q)                         # thumb distance, then the four finger bends
    up = -sf.thumb_direction(Q)[:, 1]                        # +1 the thumb points up, -1 it points down

    fig = plt.figure(figsize=(8.8, 7.4))
    grid = fig.add_gridspec(2, 2, height_ratios=(1.1, 1), hspace=0.34, wspace=0.3)
    a, b, c = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, :])

    top = 6.4
    boundary_panel(a, measures[:, 1:3], ds.y, (("fist", "fist", BLUE, "o", (0, 24)),
                                               ("open_palm", "open palm", ORANGE, "s", (12, 16)),
                                               ("point", "point", AQUA, "^", (0, 22))), (0, top), (0, top))
    rule_line(a.axvline, sr.DEFAULT_THR[1]), rule_line(a.axhline, sr.DEFAULT_THR[2])
    a.set_xlabel("bend of the index finger (radians)", fontsize=9)
    a.set_ylabel("bend of the middle finger (radians)", fontsize=9)
    a.set_title("(a) Which fingers are bent", fontsize=10, color=INK, loc="left")

    X = np.column_stack([measures[:, 0], up])
    reach = float(np.percentile(X[:, 0], 99.8)) + 0.15
    boundary_panel(b, X, ds.y, (("fist", "fist", BLUE, "o", (0, -52)),
                                ("thumb_up", "thumb up", YELLOW, "^", (0, -30)),
                                ("thumb_down", "thumb down", MAGENTA, "v", (0, 26))), (0, reach), (-1.15, 1.15))
    rule_line(b.axvline, sr.DEFAULT_THR[0]), rule_line(b.axhline, sr.THUMB_VERTICAL), rule_line(b.axhline, -sr.THUMB_VERTICAL)
    b.set_xlabel("thumb tip to index finger (hand sizes)", fontsize=9)
    b.set_ylabel("thumb direction (+1 up, -1 down)", fontsize=9)
    b.set_title("(b) Where the thumb is", fontsize=10, color=INK, loc="left")

    paths = swipe_paths([clip for clip in dl.load_clips() if clip["user"] != LEFT_OUT])
    steps = np.arange(1, dc.POINTS + 1)
    for path in paths["none"]:
        c.plot(steps, path, color="#999999", lw=0.8, alpha=0.5)
    for name, label, colour, style in (("swipe_left", "swipe left (average)", VIOLET, "-"),
                                       ("swipe_right", "swipe right (average)", GREEN, "-")):
        for path in paths[name]:
            c.plot(steps, path, color=colour, lw=0.6, alpha=0.18)
        c.plot(steps, np.mean(paths[name], axis=0), color=colour, lw=2.6, ls=style, label=label)
        middle = np.mean(paths[name], axis=0)
        peak = int(np.abs(middle).argmax())
        c.annotate(label.split(" (")[0], (steps[peak], middle[peak]), xytext=(0, 8 if middle[peak] > 0 else -14),
                   textcoords="offset points", ha="center", fontsize=9.5, fontweight="bold", color=INK,
                   bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
    rule_line(c.axhline, 0.5), rule_line(c.axhline, -0.5)
    c.set_xlim(1, dc.POINTS), c.set_ylim(-2.6, 2.6)
    c.set_xticks(steps)
    c.set_xlabel("the 16 points of one movement, in time order", fontsize=9)
    c.set_ylabel("sideways from the start (hand sizes)\n+ = towards the user's left", fontsize=9)
    c.set_title("(c) Swipes: the path of the palm (dynamic classifier)", fontsize=10, color=INK, loc="left")
    tidy(c)

    fig.legend(handles=[Line2D([], [], color=INK, lw=1.3, label="boundary learned by an SVM (a, b)"),
                        Line2D([], [], color=GREY, lw=1.3, ls=(0, (5, 3)), label="thresholds written by hand (rules)"),
                        Line2D([], [], color="#999999", lw=1.3, label="movements that are no swipe (c)")],
               loc="lower center", ncol=3, frameon=False, fontsize=8.5, bbox_to_anchor=(0.5, 0.0))
    fig.subplots_adjust(left=0.09, right=0.98, top=0.95, bottom=0.11)
    fig.savefig(OUT, dpi=200)
    print(f"{OUT.name}: {len(ds)} frames of {len(set(ds.user.tolist()))} users; paths: "
          + ", ".join(f"{len(v)} {k}" for k, v in paths.items()))


if __name__ == "__main__":
    main()
