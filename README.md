# Hand Gesture Device Control (CENG391)

Real-time hand gesture interface: a webcam finds the hand, MediaPipe gives 21 hand
landmarks, and the gestures (static poses and short swipes) are mapped to device
commands such as media and slide control. Term project for CENG391, 2026-27 Fall.

**Current state (Dec 26, 2026):** recording, validation, smoothing, normalisation, the static
classifiers, the swipe finder, calibration and the safety checks run on recorded clips. The
swipe classifier, the live demo and the final recordings are still missing. The newest state is
in [`docs/STATUS.md`](docs/STATUS.md).

## Start here (team)

1. Pull `main` and do the setup below.
2. Find your tasks in [`docs/TASKS.md`](docs/TASKS.md) and your files in [`docs/ROLES.md`](docs/ROLES.md).
3. Push and merge your own code; no approval is needed. Open a branch only for a larger part of the work, not for every task.

With Claude Code: open it in the project folder and say, for example, "My name is Berzan, start
with my next task". It reads [`CLAUDE.md`](CLAUDE.md) by itself, which tells it how we work.

## Setup

Use Python 3.13 (the tests were run with 3.13.11). `requirements.txt` has exact library versions. From the project folder:

```
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Always run the scripts with `.venv\Scripts\python.exe` (plain `python` may not work on
Windows). The hand model file `models/hand_landmarker.task` must exist. If it is
missing, download it into `models/` from
`https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task`.

Note: MediaPipe 1.5.0 has no `mp.solutions.hands`; only the Tasks API (`HandLandmarker`)
is available, so older MediaPipe tutorials will not run as written.

## Record and look at data

```
.venv\Scripts\python.exe main.py
```

A menu lets you record clips, list recorded clips, replay a clip, or print one frame as a
21x3 table. Recording keys: `SPACE` starts a clip (1.5 second countdown, then 2 seconds of
recording), `v` replays the last clip, `q` quits. Add `--show` to replay every clip
automatically after saving. After pulling updated scripts, close and reopen any running
recorder window (a running script keeps the old code).

Rules for recording:
- Use your own user id in the form `u01`, `u02`, ... and always the same one.
- Use the agreed gesture names; do not invent new spellings.
- Never commit raw video (`data/videos/`); faces are visible. It is in `.gitignore`.

## Data layout

```
data/landmarks/<user>/<gesture>.json      e.g. data/landmarks/u01/open_palm.json
```

One folder per user, one file per gesture, numbered clips inside. Each clip stores its
own background, lighting, distance and duration, and a list of frames
`{"t": seconds, "landmarks": [[x, y, z] x 21]}` (`null` when no hand was found). Values
are raw MediaPipe output: not smoothed, normalised or mirrored. Training and test sets
are split by person, never by frame.

## Folders

The code is grouped by what it does, in the order the data flows. Run every script from the project
folder, for example `.venv\Scripts\python.exe evaluation/evaluate_static.py`. Each script adds the code
folders to the import path itself, so modules still import each other by their plain name.

```
hand-gesture-device-control/
|-- CLAUDE.md               instructions that every Claude Code session reads
|-- README.md
|-- TEAM_BRIEF_methodology.md
|-- main.py                 recording menu
|-- record_landmarks.py     old copy; use data_tools/record_landmarks.py
|-- requirements.txt
|-- data_tools/             record, check and load clips
|-- processing/             smoothing, normalisation, hand features
|-- recognition/            classifiers, swipe finder, calibration
|-- runtime/                frame-by-frame system and safety checks
|-- evaluation/             experiment scripts
|-- tests/                  checks for the code above
|-- tools/                  dataset audit and report figures
|-- data/landmarks/         recorded clips, one folder per user
|-- models/                 MediaPipe hand model
|-- docs/                   plan, tasks, roles, status, runbook
|   |-- report/             drafts of the final report, one file per section
|   |-- results/            saved outputs of the experiment scripts
|   |-- figures/            figures for the report
|   `-- report_text/        older draft of Section 4.1
|-- lectures_md/            text of the course slides (lectures 1-12, recitations 1-2)
|-- report/                 LaTeX source of the report
`-- classical_baseline/     first version with skin colour and contours
```

| Folder | What is in it |
|---|---|
| `data_tools/` | `dataset_config`, `record_landmarks`, `view_clip`, `validate_dataset`, `dataset_loader` |
| `processing/` | `landmark_smoothing`, `landmark_features`, `hand_features` |
| `recognition/` | `rule_classifier`, `train_static`, `swipe_segmentation`, `calibration` |
| `runtime/` | `live_pipeline`, `trigger_gate` |
| `evaluation/` | `evaluate_static` (E1), `evaluate_smoothing` (E2), `evaluate_calibration` (E3), `evaluate_triggers` (E4), `evaluate_segmentation` (E5, swipes) |
| `tests/` | `test_*.py` checks and `synthetic_hand.py` (made-up hands used only by the checks) |
| `tools/` | `audit_dataset`, `make_report_figures`, `make_equations`, `make_swipe_figure` |

## Documents

| Path | What it is |
|---|---|
| `docs/TASKS.md` | All tasks with owner, due date, status and "done when" |
| `docs/STATUS.md` | One page: done, in progress, blocked, open questions |
| `docs/ROLES.md` | Who owns which part and which file |
| `docs/RUNBOOK.md` | Setup, recording, tests and official runs, step by step |
| `docs/RECORDING_CALENDAR.md` | Who is recorded when, with which blocks and how many clips, and the commands |
| `docs/COURSE_ALIGNMENT_PLAN.md` | How the project fits the lectures; explains changes 1 to 10 |
| `docs/Hand Gesture Recognition plan and schedule.docx` | The plan. It decides owners, dates and scope |
| `docs/Hand Gesture Recognition problem description and design.docx` | Full design reference |
| `docs/Hand Gesture Recognition in brief.docx` | Short summary |
| `docs/device_control_project_report.pdf` | Progress report of Nov 27, 2026 |
| `docs/REPORT_OUTLINE.md`, `TEAM_BRIEF_methodology.md` | Older outline and methodology brief, for background |

## Files

| Path | What it is |
|---|---|
| `main.py` | Menu for recording and viewing |
| `data_tools/dataset_config.py` | Shared label lists (gestures, backgrounds, lightings, distances). The recorder only accepts these values. Gestures: fist, open_palm, thumb_up, thumb_down, point (static); swipe_left, swipe_right (dynamic, done with the open palm); no_gesture |
| `data_tools/record_landmarks.py` | Webcam to labelled landmark clips |
| `data_tools/view_clip.py` | List, replay and print recorded clips |
| `recognition/train_static.py` | Trains and evaluates an SVM for the static gestures (clip-level cross-validation, leave-one-user-out). The pilot numbers only check the chain; see docs/results/ |
| `data_tools/dataset_loader.py` | Builds the training table for the static gestures from the clips (validate, smooth, normalise, keep stable frames, 63 numbers per row) and splits it by user. `.venv\Scripts\python.exe data_tools/dataset_loader.py` shows what would be loaded; checks: `tests/test_dataset_loader.py` |
| `data_tools/validate_dataset.py` | Checks the recorded data before training (labels, numbering, hand found, stillness, swipe direction, duplicates) and prints statistics. Run it after every recording session: `.venv\Scripts\python.exe data_tools/validate_dataset.py` |
| `processing/landmark_smoothing.py` | 1-euro filter for the landmark stream (live or recorded). `evaluation/evaluate_smoothing.py` measures its effect and tunes it; checks: `.venv\Scripts\python.exe tests/test_landmark_smoothing.py` |
| `processing/landmark_features.py` | Landmark normalisation (wrist as origin, hand size as unit, aspect-ratio correction). Checks: `.venv\Scripts\python.exe tests/test_landmark_features.py` |
| `models/` | MediaPipe hand model (pretrained by Google, not trained by us) |
| `data/` | Recorded landmark data |
| `classical_baseline/` | The first version (skin colour + contour mouse control), kept as a possible classical baseline. Has its own README. |
| `report/` | LaTeX template of the Progress and Final Report (compiled on Overleaf without errors; see its README) |
| `TEAM_BRIEF_methodology.md` | Methodology, data format, decisions and open items |

## Team

Orhun Sezgin, Abidin Zengin, Berzan Tan and Murathan Türksoy. Who does what is in
[`docs/ROLES.md`](docs/ROLES.md).
