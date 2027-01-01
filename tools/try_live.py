"""Try the recognition in front of the camera. It only shows what it recognises: no command is sent to the
computer unless --send is given, and no picture or landmark is saved. This is not the live demo
(runtime/live_demo.py, task 2.7).

    .venv\\Scripts\\python.exe tools/try_live.py                  # q or Esc closes the window
    .venv\\Scripts\\python.exe tools/try_live.py --send           # presses keys: click your slide show first
    .venv\\Scripts\\python.exe tools/try_live.py --swipes         # only swipes, with the reason for every "no"
    .venv\\Scripts\\python.exe tools/try_live.py --leave-out u05  # do not train on your own clips
    .venv\\Scripts\\python.exe tools/try_live.py --replay u09/swipe_left  # recorded clips, no camera

Poses: the SVM and the rules have to agree. Swipes: dynamic_classifier.LiveDynamicClassifier. Both go through
the command filter with its default values.
"""
import sys, pathlib  # the code lives in folders (see README): make them importable
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[1] / d) for d in ('data_tools', 'processing', 'recognition', 'runtime', 'evaluation', 'tests', 'tools')]
import argparse
import time
from collections import deque

import cv2
import numpy as np

import dataset_loader as dl
import dynamic_classifier as dc
import frame_analyzer as fa
import record_landmarks as rec
import static_rules as sr
import static_classifier as sc
import command_filter as cf

WINDOW = "try_live (q = quit)"
SHOW_S = 2.0      # how long the last event stays on the screen

# Command of every gesture, as in docs/STATUS.md "Demo commands". The open palm has none.
COMMANDS = {"swipe_left": "right", "swipe_right": "left", "thumb_up": "volumeup", "thumb_down": "volumedown",
            "fist": "esc", "point": "scroll"}
REPEATS = ("thumb_up", "thumb_down", "point")   # held: again and again; the others act once
SCROLL_STEP = -120                              # one notch of the mouse wheel, downwards


def command_of(event):
    """The command of one event of the command filter, or None."""
    if event.kind in ("press", "swipe") or (event.kind == "repeat" and event.gesture in REPEATS):
        return COMMANDS.get(event.gesture)
    return None


def send(command, keyboard):
    """Give one command to the window that has the focus. keyboard: the pyautogui module."""
    if command == "scroll":
        keyboard.scroll(SCROLL_STEP)
    else:
        keyboard.press(command)


class ExplainedSwipes:
    """The same decisions as DynamicClassifier.detect(), and a line of text about every movement."""

    def __init__(self, model):
        self.model, self.note = model, ""

    def detect(self, r):
        found, notes = self.model.detect(r), []
        for a, b in dc.movements(r):
            path = dc.features(r, a, b)
            x, answer = path[:dc.POINTS], str(self.model.svm.predict([path])[0])
            verdict = ("accepted" if answer in dc.SWIPES and dc.returns(path) else
                       "NO: hand did not come back" if answer in dc.SWIPES else "NO: SVM says not a swipe")
            lost = int((~r["present"][a:b + 1]).sum())
            notes.append(f"{verdict} | {answer}, {r['t'][b] - r['t'][a]:.1f} s, width {np.abs(x).max():.1f}, "
                         f"end {abs(x[-1]):.1f}, lost {lost}")
        self.note = "; ".join(notes) or "NO: too short"
        return found


class Recogniser:
    """All stages for one stream of frames."""

    def __init__(self, leave_out=(), swipes_only=False):
        self.swipes_only = swipes_only
        clips = [c for c in dl.load_clips() if c["user"] not in leave_out]
        if swipes_only:
            self.analyzer = fa.FrameAnalyzer(sr.StaticRules())      # its pose names are not used
        else:
            ds, _ = dl.load_static()
            ds = ds.select(~np.isin(ds.user, list(leave_out)))
            svm = sc.StaticClassifier().fit(ds.X.reshape(-1, 21, 3), ds.y, sc.clip_groups(ds))
            self.analyzer = fa.FrameAnalyzer(svm, agree_with=sr.StaticRules())
        self.explain = ExplainedSwipes(dc.DynamicClassifier().fit(clips))
        self.swipes = dc.LiveDynamicClassifier(self.explain)
        self.gate = cf.CommandFilter()

    def reset(self):
        self.analyzer.reset(), self.swipes.reset(), self.gate.reset()

    def process(self, landmarks, t, width, height):
        """One frame. Returns the result of FrameAnalyzer and the events of the command filter."""
        r = self.analyzer.process(landmarks, t, width, height)
        events, self.explain.note = [], ""
        swipe = self.swipes.update(r)
        if swipe:
            events += self.gate.on_swipe(*swipe.event())
            if not events:
                self.explain.note += " | blocked: less than 1 s after the last swipe"
        if self.swipes_only:
            return r, events
        return r, events + self.gate.update(r["t"], r["label"], r["conf"], r["calm"], r["moving"])


def shown(events):
    return [e for e in events if e.kind in ("press", "swipe")]


def replay(rec_, name):
    user, gesture = name.split("/")
    for c in dl.load_clips(users=[user], gestures=[gesture]):
        rec_.reset()
        found = []
        for lm, t in zip(c["landmarks"], c["times"]):
            r, events = rec_.process(lm, t, c["width"], c["height"])
            found += shown(events)
            if rec_.swipes_only and rec_.explain.note:
                print("   ", rec_.explain.note)
        step = float(np.median(np.diff(c["times"])))
        for i in range(1, 25):      # the clip stops, a camera does not: the hand stays where it was
            found += shown(rec_.process(c["landmarks"][-1], c["times"][-1] + i * step, c["width"], c["height"])[1])
            if rec_.swipes_only and rec_.explain.note:
                print("   ", rec_.explain.note)
        print(name, [f"{e.kind} {e.gesture} {e.t:.1f}s" for e in found], flush=True)


def camera(rec_, index, sending=False):
    mp = rec.mp
    keyboard = None
    if sending:
        import pyautogui as keyboard
        keyboard.PAUSE = 0        # no built-in wait, it would slow the camera loop
    landmarker = rec.vision.HandLandmarker.create_from_options(rec.vision.HandLandmarkerOptions(
        base_options=rec.mp_python.BaseOptions(model_asset_path=rec.MODEL_PATH),
        running_mode=rec.vision.RunningMode.VIDEO, num_hands=1))
    cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640), cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        raise SystemExit("Camera could not be opened. Is another program using it?")
    cv2.namedWindow(WINDOW)
    cv2.setWindowProperty(WINDOW, cv2.WND_PROP_TOPMOST, 1)
    print("camera open", flush=True)
    start, last_ms, last_event, times, failed = time.perf_counter(), -1, None, deque(maxlen=30), 0
    note = "keep the palm still, swipe out and back, stop"
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                failed += 1
                if failed > 100:
                    raise SystemExit("The camera gives no picture.")
                continue
            failed = 0
            t = time.perf_counter() - start
            last_ms = max(int(t * 1000), last_ms + 1)
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            hands = landmarker.detect_for_video(image, last_ms).hand_landmarks
            lm = np.array([[p.x, p.y, p.z] for p in hands[0]]) if hands else None
            h, w = frame.shape[:2]
            r, events = rec_.process(lm, t, w, h)
            times.append(t)
            fps = (len(times) - 1) / (times[-1] - times[0]) if len(times) > 1 else 0.0
            for e in events:
                command = command_of(e)
                if command and keyboard:
                    try:
                        send(command, keyboard)
                        print(f"{e.t:6.1f}s  sent   {command}", flush=True)
                    except keyboard.FailSafeException:       # mouse in a screen corner: the user's stop
                        keyboard = None
                        print("mouse in a corner: no more commands are sent", flush=True)
            for e in shown(events):
                last_event = e
                print(f"{e.t:6.1f}s  {e.kind:<6} {e.gesture}", flush=True)

            if rec_.explain.note:                      # a movement has just ended
                note = rec_.explain.note
                print(f"{t:6.1f}s  {note}", flush=True)

            view = cv2.flip(frame, 1)
            if hands:
                rec.draw_hand(view, hands[0])
            pose = f"{r['label']} {r['conf']:.2f}" if r["present"] else "no hand"
            if rec_.swipes_only:
                pose = "no hand" if not r["present"] else "MOVING" if rec_.swipes.active else "ready"
            elif rec_.swipes.active:
                pose += " | MOVING"
            cv2.putText(view, note, (10, h - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 255, 255), 1)
            for text, y, scale, colour in ((f"now: {pose}", 30, 0.8, (0, 255, 255)),
                                           (f"{fps:.0f} fps", 60, 0.6, (255, 255, 255))):
                cv2.putText(view, text, (10, y), cv2.FONT_HERSHEY_SIMPLEX, scale, colour, 2)
            if last_event and t - last_event.t < SHOW_S:
                cv2.putText(view, last_event.gesture.upper(), (10, h - 25), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 255, 0), 4)
            cv2.imshow(WINDOW, view)
            if cv2.waitKey(1) & 0xFF in ((ord("q"),) if sending else (ord("q"), 27)) or cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        cap.release()
        landmarker.close()
        cv2.destroyAllWindows()
    print("closed", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--camera", type=int, default=0)
    p.add_argument("--send", action="store_true", help="press the keys of the demo commands")
    p.add_argument("--swipes", action="store_true", help="test only the swipes and say why a movement is no swipe")
    p.add_argument("--leave-out", nargs="*", default=[], help="user ids whose clips are not used for training")
    p.add_argument("--replay", nargs="*", help="recorded clips instead of the camera, e.g. u09/swipe_left")
    args = p.parse_args()
    t = time.perf_counter()
    rec_ = Recogniser(args.leave_out, args.swipes)
    print(f"models trained in {time.perf_counter() - t:.1f} s", flush=True)
    if args.replay:
        for name in args.replay:
            replay(rec_, name)
    else:
        camera(rec_, args.camera, args.send)


if __name__ == "__main__":
    main()
