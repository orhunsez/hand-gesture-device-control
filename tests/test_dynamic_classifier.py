"""Checks of recognition/dynamic_classifier.py on synthetic palm paths.

    .venv\\Scripts\\python.exe tests/test_dynamic_classifier.py
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import numpy as np

import dynamic_classifier as dc


def path(x, fps=20.0, size=100.0, start=(300.0, 200.0)):
    """A FrameAnalyzer-like result for a palm that moves x hand sizes sideways."""
    x = np.asarray(x, dtype=float)
    t = np.arange(len(x)) / fps
    centre = np.column_stack([start[0] + x * size, np.full(len(x), start[1])])
    speed = np.concatenate([[np.nan], np.abs(np.diff(x)) * fps])
    return {"t": t, "centre": centre, "size": np.full(len(x), size), "speed": speed,
            "present": np.ones(len(x), dtype=bool)}


def check(name, ok):
    if not ok:
        print("FAIL:", name)
        sys.exit(1)
    print("ok  ", name)


def frames(r):
    """The frames of a result one by one, as FrameAnalyzer.process() gives them."""
    return [{key: r[key][i] for key in r} for i in range(len(r["t"]))]


def run_live(live, r):
    return [s for s in (live.update(f) for f in frames(r)) if s]


class SignModel(dc.DynamicClassifier):
    """detect() of the real classifier, but the "SVM" only looks at the sign of the path."""
    def __init__(self):
        self.svm = self

    def predict(self, paths):
        return ["swipe_left" if x[:dc.POINTS].sum() > 0 else "swipe_right" for x in paths]


def main():
    out = np.linspace(0, 1, 9)
    swipe = np.concatenate([np.zeros(10), out, np.ones(6), out[::-1], np.zeros(10)])   # 0.3 s pause at the turn
    r = path(swipe)
    spans = dc.movements(r)
    check("closing keeps the two strokes of a swipe in one movement", len(spans) == 1)
    check("a still hand gives no movement", dc.movements(path(np.zeros(40))) == [])

    a, b = spans[0]
    other = path(swipe, size=40.0, start=(100.0, 50.0))
    check("features do not change with position and hand size",
          np.allclose(dc.features(r, a, b), dc.features(other, a, b)))
    check("features have 2 x 16 numbers", dc.features(r, a, b).shape == (2 * dc.POINTS,))

    truth = dc.true_interval(r)
    check("the true interval covers the swipe", truth is not None and dc.iou(truth, (r["t"][a], r["t"][b])) > 0.5)
    check("IoU of two intervals", abs(dc.iou((0, 2), (1, 3)) - 1 / 3) < 1e-9 and dc.iou((0, 1), (2, 3)) == 0.0)

    clip = {"gesture": "swipe_left"}
    hit = (truth[0], truth[1], "swipe_left")
    check("right label and time is found once, a second one is false", dc.score(clip, r, [hit, hit]) == (1, 0, 1))
    check("wrong label is a miss and a false swipe",
          dc.score(clip, r, [(truth[0], truth[1], "swipe_right")]) == (0, 1, 1))
    check("any swipe in a static clip is false", dc.score({"gesture": "fist"}, r, [hit]) == (0, 0, 1))
    row = (dc.features(r, a, b), "swipe_left")
    (x, label), = dc.mirrored([row])
    check("the mirror swaps the direction and changes the sign of x only",
          label == "swipe_right" and np.allclose(x[:dc.POINTS], -row[0][:dc.POINTS])
          and np.allclose(x[dc.POINTS:], row[0][dc.POINTS:]))
    check("mirroring twice gives the row back",
          np.allclose(dc.mirrored(dc.mirrored([row]))[0][0], row[0]) and dc.mirrored([(row[0], dc.NOT_SWIPE)])[0][1] == dc.NOT_SWIPE)
    one_way = path(np.concatenate([np.zeros(10), out, np.ones(10)]))
    a1, b1 = dc.movements(one_way)[0]
    check("a swipe comes back to its start", dc.returns(dc.features(r, a, b)))
    check("a one-way movement does not", not dc.returns(dc.features(one_way, a1, b1)))

    live = dc.LiveDynamicClassifier(SignModel())
    rest = np.zeros(20)
    two = path(np.concatenate([swipe, rest, -swipe, rest]))
    got = run_live(live, two)
    check("live: two swipes give two answers in the right order", [s.label for s in got] == ["swipe_left", "swipe_right"])
    check("live: the same movements as on the whole clip",
          [(s.t_start, s.t_end, s.label) for s in got] == SignModel().detect(two))
    check(f"live: the answer comes {got[0].t - got[0].t_end:.2f} s after the movement",
          dc.CLOSE_GAP_S <= got[0].t - got[0].t_end <= dc.CLOSE_GAP_S + 0.1)
    check("live: event() fits CommandFilter.on_swipe", got[0].event() == (got[0].t, "swipe_left", got[0].conf))
    live.reset()
    check("live: a still hand and a one-way movement give nothing",
          run_live(live, path(np.zeros(60))) == []
          and run_live(dc.LiveDynamicClassifier(SignModel()), path(np.concatenate([np.zeros(10), out, np.ones(30)]))) == [])
    lost = path(np.concatenate([swipe, rest]))
    for key in ("speed", "size"):
        lost[key][22:] = np.nan
    lost["centre"][22:], lost["present"][22:] = np.nan, False
    check("live: a hand that disappears in the middle gives nothing", run_live(dc.LiveDynamicClassifier(SignModel()), lost) == [])
    print("All checks passed.")


if __name__ == "__main__":
    main()
