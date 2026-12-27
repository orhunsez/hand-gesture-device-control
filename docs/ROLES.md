# Roles

Who owns what in group G19. Tasks and their status are in [TASKS.md](TASKS.md). Dates are decided in the [plan and schedule](<Hand Gesture Recognition plan and schedule.docx>). If the two files disagree, the plan counts.

| Person | Owns and decides | Does not do |
|---|---|---|
| Abidin Zengin | The swipe classifier, the filter comparison, report Section 4, the final PDF | Does not run the official experiments |
| Orhun Sezgin (lead) | The dates, the code freeze, the static classifiers, calibration, safety checks, the evaluation for several people, the live demo, report Section 5 | – |
| Berzan Tan | The recordings, the validator rules, the swipe finder, the Otsu check, report Sections 3 and 8, the AI declaration, the deck file | Does not change old clips without telling Murathan |
| Murathan Türksoy | The official runs, the run log, the references, report Sections 1, 2, 6 and 7 and the abstract, the number check of the slides | Does not change code after the freeze on Dec 30, 2026, and never to make a run pass |

`[ASSUMPTION]` The progress report names no lead. Orhun took over the lead on Dec 26, 2026; before that, the default was Abidin.

Everyone pushes and merges their own code. No approval from the lead or anyone else is needed.

## One lead for each shared item

| Shared item | Lead | Others |
|---|---|---|
| Final report | Abidin assembles it | Each section has its own owner; everyone reads all of it on Jan 3, 2027 |
| Slides | Berzan holds the file | Everyone writes and presents their own slides |
| Live demo | Orhun | Abidin delivers the swipe classifier |
| Recordings | Berzan | Everyone gets recorded and brings people |
| Run log | Murathan | Everyone reads it, nobody else writes in it |
| `docs/STATUS.md` | Orhun | Every owner sends changes when a task starts or ends |
| `docs/TASKS.md` | Orhun | Every owner changes the status of their own tasks |

## Who owns which file

| Files | Owner |
|---|---|
| `data_tools/dataset_config.py`, `data_tools/dataset_loader.py`, `data_tools/record_landmarks.py`, `data_tools/view_clip.py`, `main.py`, `requirements.txt` | Abidin |
| `processing/landmark_smoothing.py`, `processing/landmark_features.py`, `evaluation/evaluate_smoothing.py` | Abidin |
| `recognition/dynamic_classifier.py` (planned) | Abidin |
| `processing/hand_features.py`, `recognition/rule_classifier.py`, `recognition/train_static.py`, `recognition/calibration.py` | Orhun |
| `runtime/`, `evaluation/evaluate_static.py`, `evaluation/evaluate_calibration.py`, `evaluation/evaluate_triggers.py` | Orhun |
| `evaluation/evaluate_people.py`, `processing/frame_quality.py` (both planned) | Orhun |
| `data/landmarks/`, `data_tools/validate_dataset.py` | Berzan (everyone may add new clips) |
| `recognition/swipe_segmentation.py`, `evaluation/evaluate_segmentation.py`, `evaluation/evaluate_thresholds.py` (planned) | Berzan |
| `docs/results/`, `docs/RUNBOOK.md`, `docs/report/references.md` | Murathan |
| The three Word files, `docs/STATUS.md`, `docs/ROLES.md`, `docs/TASKS.md`, `CLAUDE.md`, `README.md` | Orhun |
| A test file in `tests/` | The owner of the file it tests |

Three tasks change a file of someone else. Tell the owner before you start:

- Berzan changes `data_tools/dataset_loader.py` (Abidin) and `recognition/train_static.py` (Orhun) in task 3.5.
- Murathan changes `recognition/train_static.py` (Orhun) in task 4.5.
- Abidin changes `processing/hand_features.py` (Orhun) in task 1.9.

## When we disagree

1. A change to someone else's part goes to its owner first.
2. If the two do not agree after one day, the lead decides.
3. If the lead is one of the two, the other two members decide together.
