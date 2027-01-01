"""Figure for report section 4.6: how the classifiers are trained and used -> docs/figures/fig_flow.png

    .venv\\Scripts\\python.exe tools/make_flow_figure.py

A drawing of what the code does, with no measured numbers. Static gestures: static_classifier.py (SVM)
and static_rules.py; the two must give the same name in the try-out tool (tools/try_live.py). Dynamic
gestures: dynamic_classifier.py (SVM), which accepts a swipe only if the hand has come back, with the two
limits of dynamic_rules.py.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

OUT = pathlib.Path(__file__).resolve().parents[1] / "docs" / "figures" / "fig_flow.png"
INK, GREY, LANE = "#191919", "#666666", "#f5f5f5"
STYLES = {"step": ("#ffffff", "#8a8a8a", "-"), "svm": ("#e3effc", "#257de0", "-"),
          "rules": ("#ffffff", "#666666", (0, (4, 2.5))), "yes": ("#e0f5ee", "#00a080", "-"),
          "no": ("#eeeeee", "#8a8a8a", "-")}
W, H = 1.62, 0.78


def box(ax, x, y, text, style="step", w=W, h=H, bold=False):
    face, edge, line = STYLES[style]
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=face, ec=edge, lw=1.5, ls=line, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=8.6, color=INK, zorder=3,
            fontweight="bold" if bold else "normal", linespacing=1.35)
    return {"left": (x - w / 2, y), "right": (x + w / 2, y), "top": (x, y + h / 2), "bottom": (x, y - h / 2)}


def arrow(ax, *points, label=None, at=None, dashed=False):
    """A line through the points with an arrow head at the last one."""
    style = (0, (4, 2.5)) if dashed else "-"
    for a, b in zip(points[:-2], points[1:-1]):
        ax.plot(*zip(a, b), color=GREY, lw=1.2, ls=style, zorder=1)
    ax.annotate("", xy=points[-1], xytext=points[-2], zorder=1,
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.2, ls=style, shrinkA=0, shrinkB=0))
    if label:
        ax.text(*at, label, fontsize=8, color=GREY, ha="center", va="center", zorder=3,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def main():
    fig, ax = plt.subplots(figsize=(11.4, 7.0))
    ax.set_xlim(0, 13.4), ax.set_ylim(0, 8.2)
    ax.axis("off")
    for bottom, height, title in ((5.35, 2.75, "TRAINING  (once, from our recorded clips)"),
                                  (0.1, 5.0, "USE  (every camera frame)")):
        ax.add_patch(FancyBboxPatch((0.08, bottom), 13.24, height, boxstyle="round,pad=0,rounding_size=0.2",
                                    fc=LANE, ec="none", zorder=0))
        ax.text(0.3, bottom + height - 0.27, title, fontsize=10, fontweight="bold", color=INK, va="center")

    # ---- training: the static SVM (upper line) and the dynamic SVM (lower line)
    y1, y2 = 7.0, 5.9
    clips = box(ax, 1.15, (y1 + y2) / 2, "Recorded clips\n21 hand points\nper frame")
    prep = box(ax, 3.35, (y1 + y2) / 2, "Smooth and\nnormalise")
    arrow(ax, clips["right"], prep["left"])
    still = box(ax, 5.75, y1, "Keep the frames\nwith a still hand")
    nums = box(ax, 8.1, y1, "29 numbers\n+ gesture name\n(or no gesture)")
    learn = box(ax, 10.75, y1, "Static SVM learns\nthe boundaries", "svm", w=2.0, bold=True)
    path = box(ax, 5.75, y2, "Path of the palm,\n16 points")
    names = box(ax, 8.1, y2, "32 numbers\n+ swipe left, right\nor no gesture")
    learn2 = box(ax, 10.75, y2, "Dynamic SVM learns\nthe boundaries", "svm", w=2.0, bold=True)
    for end in (still, path):
        arrow(ax, prep["right"], (4.6, prep["right"][1]), (4.6, end["left"][1]), end["left"])
    for a, b in ((still, nums), (nums, learn), (path, names), (names, learn2)):
        arrow(ax, a["right"], b["left"])

    # ---- use
    y_svm, y_rules, y_swipe = 3.85, 2.55, 0.9
    mid = (y_svm + y_rules) / 2
    cam = box(ax, 1.15, mid, "Camera\nMediaPipe:\n21 hand points")
    prep2 = box(ax, 3.35, mid, "Smooth and\nnormalise\n(same as above)")
    arrow(ax, cam["right"], prep2["left"])
    f1 = box(ax, 5.75, y_svm, "29 numbers")
    f2 = box(ax, 5.75, y_rules, "Finger bends,\nthumb position")
    svm = box(ax, 8.1, y_svm, "Static SVM\nnames the pose", "svm", bold=True)
    rules = box(ax, 8.1, y_rules, "Static rules\n(written by hand)\nname the pose", "rules", h=0.9, bold=True)
    for end in (f1, f2):
        arrow(ax, prep2["right"], (4.6, mid), (4.6, end["left"][1]), end["left"])
    arrow(ax, f1["right"], svm["left"])
    arrow(ax, f2["right"], rules["left"])

    cx, dx, dy = 10.1, 0.82, 0.55
    ax.add_patch(Polygon([(cx - dx, mid), (cx, mid + dy), (cx + dx, mid), (cx, mid - dy)],
                         fc="white", ec=INK, lw=1.5, zorder=2))
    ax.text(cx, mid, "Same\nname?", ha="center", va="center", fontsize=9, fontweight="bold", color=INK, zorder=3)
    arrow(ax, svm["right"], (cx, y_svm), (cx, mid + dy))
    arrow(ax, rules["right"], (cx, y_rules), (cx, mid - dy))
    yes = box(ax, 12.1, y_svm - 0.15, "Static gesture\naccepted", "yes", w=1.5, bold=True)
    no = box(ax, 12.1, y_rules + 0.15, "No gesture", "no", w=1.5)
    for end, label in ((yes, "yes"), (no, "no")):
        arrow(ax, (cx + dx, mid), (11.12, mid), (11.12, end["left"][1]), end["left"], label=label,
              at=(11.12, (mid + end["left"][1]) / 2))

    path2 = box(ax, 5.75, y_swipe, "Path of the palm\nof one movement")
    swipe = box(ax, 8.1, y_swipe, "Dynamic SVM\nnames the\nmovement", "svm", h=0.9, bold=True)
    back = box(ax, 10.1, y_swipe, "Dynamic rules\n(written by hand)\nhand came back?", "rules", h=0.9, bold=True)
    out = box(ax, 12.1, y_swipe + 0.4, "Swipe left\nor right", "yes", w=1.5, h=0.62, bold=True)
    none = box(ax, 12.1, y_swipe - 0.4, "No gesture", "no", w=1.5, h=0.62)
    arrow(ax, prep2["bottom"], (3.35, y_swipe), path2["left"])
    arrow(ax, path2["right"], swipe["left"])
    arrow(ax, swipe["right"], back["left"])
    for target, label in ((out, "yes"), (none, "no")):
        arrow(ax, back["right"], (11.12, y_swipe), (11.12, target["left"][1]), target["left"], label=label,
              at=(11.12, (y_swipe + target["left"][1]) / 2))

    # ---- the trained models go into the system in use
    arrow(ax, learn["right"], (12.15, y1), (12.15, 4.75), (8.1, 4.75), svm["top"], dashed=True,
          label="trained static model", at=(10.2, 4.75))
    arrow(ax, learn2["right"], (13.1, y2), (13.1, 1.75), (8.1, 1.75), swipe["top"], dashed=True,
          label="trained dynamic model", at=(10.4, 1.75))

    fig.tight_layout(pad=0.2)
    fig.savefig(OUT, dpi=200)
    print(OUT.name)


if __name__ == "__main__":
    main()
