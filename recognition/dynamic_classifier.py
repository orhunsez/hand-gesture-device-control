"""Swipe classifier (report section 4.6, change 3): name every movement of the hand.

    .venv\\Scripts\\python.exe recognition/dynamic_classifier.py

In code:
    model = SwipeClassifier().fit(dl.load_clips())
    found = model.detect(result)     # result: FrameAnalyzer.process_clip(); gives [(t_start, t_end, label)]

    live = LiveSwipeDetector(model)                       # live demo, instead of SwipeSegmenter
    r = analyzer.process(landmarks, t, width, height)     # one camera frame
    swipe = live.update(r)                                # a LiveSwipe, or None
    if swipe:
        gate.on_swipe(*swipe.event())
The live answer comes about CLOSE_GAP_S after the hand has stopped: only then is it clear that the pause
is the end of the movement and not the turning point.

Steps, with the lecture each one comes from:
  1. Segmentation: a frame is "moving" when the palm-centre speed is above MOVE_SPEED (thresholding).
  2. Morphological closing of this 1-D binary signal (L11): a swipe stops for a moment at its turning
     point, and closing fills that gap so the two strokes stay one movement.
  3. The palm path is translated to its start and scaled by the hand size, with one 3x3 homogeneous
     matrix (L12), then resampled to POINTS points by linear interpolation (L12, slides 48-49).
  4. An SVM (L8, slide 29) answers swipe_left, swipe_right or not_swipe.
     A swipe from the SVM is only accepted if the hand has come back to where it started.
  5. A swipe counts as found if the label is right and the IoU in time is above 0.5 (L8, slide 24);
     precision and recall per person (L8).

Ground truth in time: the clips carry a label but no start and end. They are marked automatically:
from the first to the last frame in which the palm centre is more than TRUTH_OFFSET hand sizes away
horizontally from where it started. This is our own rule and not a hand annotation; it reads the same
landmarks as the detector, so the IoU is not a fully independent measure.

Every training path is also used mirrored (left and right swapped, L12), which gives the two directions
the same number of examples. Test clips are never mirrored. This step was added after the first results
on the current clips had been seen, so new recordings have to confirm it.

The return condition uses the two limits of the fixed swipe finder (swipe_segmentation.py). Like
the mirror, it was added after results on the current clips had been seen.

The constants were set before the first run and are not tuned on any user. People are tested in turn
with that person left out of the training; u99 (pilot) and u01 (same hand) are only used for training.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
from collections import deque
from typing import NamedTuple

import cv2
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

import dataset_loader as dl
import live_pipeline as lp
import rule_classifier as rc
import swipe_segmentation as ss

MOVE_SPEED = 0.5      # hand sizes per second (the tau_off of the swipe finder)
CLOSE_GAP_S = 0.5     # pauses shorter than this are closed; longest pause at a pilot turning point 0.40 s
MIN_MOVE_S = 0.25     # shorter movements are jitter
TRUTH_OFFSET = 0.15   # hand sizes; a still hand moves about 0.01
POINTS = 16
RATE_FRAMES = 30      # the live detector measures the frame rate on this many frames
IOU_MIN = 0.5
SWIPES = ("swipe_left", "swipe_right")
NOT_SWIPE = "not_swipe"
TRAIN_ONLY = ("u99", "u01")


def analyze(clip):
    """Smoothed palm motion of a recorded clip (the classifier inside the analyzer is not used here)."""
    return lp.FrameAnalyzer(rc.RuleClassifier()).process_clip(
        clip["landmarks"], clip["times"], clip["width"], clip["height"])


def gap_frames(t):
    """Length of the closing in frames (odd). Pauses with fewer frames than this are closed."""
    return int(round(CLOSE_GAP_S / np.median(np.diff(t)))) | 1


def movements(r):
    """Candidate movements as (first frame, last frame): threshold on speed, then closing in time."""
    t = r["t"]
    if len(t) < 3:
        return []
    with np.errstate(invalid="ignore"):
        moving = (r["speed"] > MOVE_SPEED).astype(np.uint8)
    k = gap_frames(t)
    padded = np.pad(moving, k)                                       # so the clip border is not "moving"
    closed = cv2.morphologyEx(padded.reshape(-1, 1), cv2.MORPH_CLOSE, np.ones((k, 1), np.uint8)).ravel()[k:-k]
    edges = np.flatnonzero(np.diff(np.concatenate([[0], closed, [0]])))
    out = []
    for first, after in zip(edges[::2], edges[1::2]):
        first, last = max(int(first) - 1, 0), int(after) - 1         # include the frame before the onset
        if t[last] - t[first] >= MIN_MOVE_S and r["present"][first:last + 1].sum() >= 3:
            out.append((first, last))
    return out


def features(r, first, last):
    """The palm path of frames first..last as 2 * POINTS numbers, independent of position, size and speed."""
    keep = np.flatnonzero(r["present"][first:last + 1]) + first
    t, c = r["t"][keep], r["centre"][keep]
    s = 1.0 / np.median(r["size"][keep])
    H = np.array([[s, 0, -s * c[0, 0]], [0, s, -s * c[0, 1]], [0, 0, 1.0]])   # translate to start, scale
    p = (H @ np.column_stack([c, np.ones(len(c))]).T)[:2]
    ti = np.linspace(t[0], t[-1], POINTS)
    return np.concatenate([np.interp(ti, t, p[0]), np.interp(ti, t, p[1])])


def returns(path):
    """Has the hand come back? path: features() of a movement; only its x values are used."""
    x = path[:POINTS]
    return abs(x[-1]) <= ss.RETURN_TOL and abs(x[-1]) <= ss.RETURN_FRACTION * np.abs(x).max()


def true_interval(r):
    """(t_start, t_end) of the swipe in a swipe clip, or None if the hand never left its start."""
    keep = np.flatnonzero(r["present"])
    if len(keep) < 3:
        return None
    x = r["centre"][keep, 0]
    away = keep[np.abs(x - np.median(x[:5])) / np.median(r["size"][keep]) > TRUTH_OFFSET]
    return (float(r["t"][away[0]]), float(r["t"][away[-1]])) if len(away) > 1 else None


def iou(a, b):
    inter = max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
    union = (a[1] - a[0]) + (b[1] - b[0]) - inter
    return inter / union if union > 0 else 0.0


def mirrored(rows):
    """The same rows seen in a mirror: x changes sign, swipe_left and swipe_right swap."""
    swap = dict(zip(SWIPES, SWIPES[::-1]))
    return [(np.concatenate([-x[:POINTS], x[POINTS:]]), swap.get(label, label)) for x, label in rows]


def examples(clip, r):
    """Training rows (features, label) of one clip. Static and no_gesture clips give only not_swipe."""
    spans = [(r["t"][a], r["t"][b], a, b) for a, b in movements(r)]
    if clip["gesture"] not in SWIPES:
        rows = [(features(r, a, b), NOT_SWIPE) for _, _, a, b in spans]
        if r["present"].sum() >= 3:
            rows.append((features(r, 0, len(r["t"]) - 1), NOT_SWIPE))   # the whole still clip
        return rows
    truth = true_interval(r)
    if truth is None:
        return []
    frames = np.flatnonzero((r["t"] >= truth[0]) & (r["t"] <= truth[1]))
    rows = [(features(r, frames[0], frames[-1]), clip["gesture"])] if r["present"][frames].sum() >= 3 else []
    for t0, t1, a, b in spans:
        rows.append((features(r, a, b), clip["gesture"] if iou((t0, t1), truth) > IOU_MIN else NOT_SWIPE))
    return rows


class SwipeClassifier:
    def fit(self, clips, results=None):
        results = results or [analyze(c) for c in clips]
        rows = [row for c, r in zip(clips, results) for row in examples(c, r)]
        rows += mirrored(rows)
        X, y = np.array([x for x, _ in rows]), np.array([label for _, label in rows])
        self.svm = make_pipeline(StandardScaler(), SVC(C=10.0, gamma="scale", class_weight="balanced"))
        self.svm.fit(X, y)
        return self

    def detect(self, r):
        """Swipes of a clip as (t_start, t_end, label)."""
        spans = movements(r)
        if not spans:
            return []
        paths = np.array([features(r, a, b) for a, b in spans])
        return [(float(r["t"][a]), float(r["t"][b]), str(g))
                for (a, b), path, g in zip(spans, paths, self.svm.predict(paths)) if g in SWIPES and returns(path)]


class LiveSwipe(NamedTuple):
    t: float           # when the answer was given
    label: str
    conf: float        # always ss.CONFIDENCE: the SVM gives no probability
    t_start: float     # the movement itself
    t_end: float

    def event(self):
        """(t, label, confidence): the arguments of TriggerGate.on_swipe."""
        return self.t, self.label, self.conf


class LiveSwipeDetector:
    """SwipeClassifier for the camera stream: one frame at a time, past frames only. It collects the frames of
    one movement and gives them to SwipeClassifier.detect() once the hand has been slow for gap_frames()."""

    def __init__(self, model):
        self.model = model
        self.reset()

    def reset(self):
        self.recent = deque(maxlen=RATE_FRAMES)   # frame times, for the frame rate
        self.frames = []                          # at rest: only the latest frame
        self.active, self.quiet = False, 0

    def update(self, frame):
        """One result of FrameAnalyzer.process(). Returns a LiveSwipe when a swipe has ended, else None."""
        t = float(frame["t"])
        if self.recent and t <= self.recent[-1]:
            return None                           # duplicate or backwards time
        self.recent.append(t)
        if not self.active:
            self.frames = self.frames[-1:]        # the frame before the onset belongs to the movement
        self.frames.append(frame)
        if frame["speed"] > MOVE_SPEED:           # False without a hand (NaN)
            self.active, self.quiet = True, 0
            return None
        self.quiet += 1
        if not self.active or self.quiet < gap_frames(self.recent):
            return None
        r = {key: np.array([f[key] for f in self.frames]) for key in ("t", "speed", "present", "centre", "size")}
        self.active = False
        found = self.model.detect(r)
        if not found:
            return None
        t_start, t_end, label = found[-1]
        return LiveSwipe(t, label, ss.CONFIDENCE, t_start, t_end)


def score(clip, r, detections):
    """(found, missed, false) of one clip. One true swipe can be found only once."""
    truth = true_interval(r) if clip["gesture"] in SWIPES else None
    found = 0
    for t0, t1, label in detections:
        if not found and truth and label == clip["gesture"] and iou((t0, t1), truth) > IOU_MIN:
            found = 1
    return found, int(clip["gesture"] in SWIPES and not found), len(detections) - found


def table(title, totals):
    print(title)
    print(f"{'person':<8} {'swipes':>6} {'found':>6} {'missed':>6} {'false':>6} {'precision':>10} {'recall':>7}")
    rows = list(totals.items()) + [("all", [sum(v[i] for v in totals.values()) for i in range(3)])]
    for user, (found, missed, false) in rows:
        precision = f"{found / (found + false):.2f}" if found + false else "-"
        recall = f"{found / (found + missed):.2f}" if found + missed else "-"
        print(f"{user:<8} {found + missed:>6} {found:>6} {missed:>6} {false:>6} {precision:>10} {recall:>7}")
    print()


def main():
    clips = dl.load_clips()
    results = [analyze(c) for c in clips]
    users = sorted({c["user"] for c in clips} - set(TRAIN_ONLY))
    ours, finder = {}, {}
    for u in users:
        train = [i for i, c in enumerate(clips) if c["user"] != u]
        model = SwipeClassifier().fit([clips[i] for i in train], [results[i] for i in train])
        ours[u], finder[u] = np.zeros(3, int), np.zeros(3, int)
        for c, r in zip(clips, results):
            if c["user"] != u:
                continue
            ours[u] += score(c, r, model.detect(r))
            old = ss.SwipeSegmenter().segment_clip(r)
            finder[u] += score(c, r, [(s.t_start, s.t_end, s.label) for s in old])

    n_swipe = sum(c["gesture"] in SWIPES for c in clips)
    print(f"Clips: {len(clips)} without a validator ERROR ({n_swipe} swipe); "
          f"each of {', '.join(users)} is tested with that person left out; "
          f"{', '.join(TRAIN_ONLY)} are only used for training\n")
    table("SVM on the palm path (16 points)", ours)
    table("Fixed rules (swipe_segmentation.py), same clips and same matching", finder)


if __name__ == "__main__":
    main()
