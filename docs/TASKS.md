# Tasks

Every task with its owner, due date, status and "done when" line. Copied on Dec 26, 2026 from the [plan and schedule](<Hand Gesture Recognition plan and schedule.docx>), so that people and Claude can read and update it in Git.

- **Status counts here.** Do not update the status column in the Word file any more.
- **Dates, owners and scope are still decided in the Word plan.** If they change, Orhun changes both files.
- Use only these words: `Not started`, `In progress`, `Done`, `Blocked`, `Cut`.
- Change only the rows of your own tasks, in the same pull request as the work.
- A due date without a time means 22:00. "Change 1" to "change 10" are explained in [COURSE_ALIGNMENT_PLAN.md](COURSE_ALIGNMENT_PLAN.md).

Jump to your part: [Abidin](#abidin-zengin-swipe-classifier-and-final-report) (1.x), [Orhun](#orhun-sezgin-lead-static-gestures-safety-checks-and-live-demo) (2.x), [Berzan](#berzan-tan-recordings-swipe-finder-and-slide-deck) (3.x), [Murathan](#murathan-türksoy-official-runs-report-and-references) (4.x).

## Milestones

There are two final dates. On Jan 4, 2027 we hand in the final report and the repository. They show the method, the experiments E1 to E9 and an honest discussion. On Jan 8, 2027 we present for 10 minutes. The talk shows the idea, a live demo and the main results.

The report comes before the presentation. So the experiments are done for the report, and the slides are made from it afterwards. A due date without a time means 22:00 on that day.

| Date | Milestone | What must be ready |
|---|---|---|
| Dec 26, 2026 | Documents | This plan, the design document, the brief, roles, runbook and status page |
| Dec 27, 2026 | Questions answered | Changes 1 and 2, exact library versions, references, recording calendar, answers to the open questions |
| Dec 28, 2026 | First recordings | Two people with all four blocks; the evaluation for several people; the filter comparison |
| Dec 29, 2026 | Swipe classifier | Changes 3, 7 and 10; first version of the live demo |
| Dec 30, 2026, 12:00 | Small-sample run | Every command tried on the clips of two people |
| Dec 30, 2026, 18:00 | All recordings | The part that every experiment depends on |
| Dec 30, 2026 | Code freeze | Everything merged, tests pass. No new features after this. |
| Dec 31, 2026 | Full runs, part 1 | E1, E2 and E5; draft of Section 3 |
| Jan 1, 2027, 18:00 | Full runs, part 2 | E3, E4 and E6 to E9; draft of Section 4 by 22:00 |
| Jan 2, 2027 | Full draft | All sections of the report written |
| Jan 3, 2027 | Final check | Everyone has read the report; one PDF is assembled |
| Jan 4, 2027 | Final report | Report handed in, repository complete |
| Jan 5, 2027 | Slides started | Deck skeleton 12:00, first drafts 22:00 |
| Jan 6, 2027 | Deck frozen | Demo run-through 10:00, second drafts 14:00, number check 18:00, freeze 22:00 |
| Jan 7, 2027 | Rehearsal | One timed run at 18:00, with the demo |
| Jan 8, 2027 | Presentation | 10 minutes with a live demo; the backup video is ready |

### What we cut if time is short

Cut from the top. Never cut the recordings, changes 1 to 4, the Discussion or the Conclusion.

1. The guided live calibration. It has no task here, so it is already cut.
1. Change 10, template matching (task 4.5).
1. Change 9, one matrix and mirror step (task 1.9).
1. Change 7, Otsu (task 3.6).
1. Change 6, filter comparison (task 1.7).
1. Change 5, brightening (task 2.8).

If the recordings run late, record fewer clips per gesture, but always all four blocks.

### Changes to older dates

Table 2 of the progress report planned the end of the recordings for Dec 13 and the swipe classifier for Dec 27. Neither is finished, so both have new dates here. The report planned experiments until Jan 3. They now end on Jan 1, because the report needs their numbers on Jan 2.

## How we work

- Every task has one owner, a due date and a "done when" line. It is finished when that line is true.
- Code goes in through pull requests. The lead reviews and merges them. Abidin does this for the lead's own pull requests.
- New ideas go to the open-questions list at the end of the next meeting. We adopt them only if the group agrees and the dates still hold.
- Anyone blocked for more than a day says so in the group chat, with what they need. Before Jan 4 do not wait a day: write after two hours.
- The owner updates the status when a task starts and when it is done.
- After the code freeze on Dec 30 nobody changes code, unless a run fails. Then the owner of that file fixes it, and the lead merges the fix. If the file is Orhun's, Abidin merges it.

`[ASSUMPTION]` Orhun is the lead. The progress report names no lead. Orhun set this on Dec 26, 2026; before that, the default was Abidin.

## Abidin Zengin: swipe classifier and final report

This area builds the swipe classifier and puts the report together. The live demo waits for the classifier. Abidin also reviews and merges Orhun's pull requests.

| # | Task | Due | Status | Done when |
|---|---|---|---|---|
| 1.1 | Project scope and report outline | – | Done | `docs/REPORT_OUTLINE.md` exists (finished Oct 31, 2026). |
| 1.2 | Recording tool, label lists and data format | – | Done | main.py records labelled clips (finished Nov 21, 2026). |
| 1.3 | Normalisation, smoothing, data validation and data loader | – | Done | Their test files pass (finished Nov 21, 2026). |
| 1.4 | First static classifier on one hand | – | Done | The pilot result is saved in `docs/results/` (finished Nov 21, 2026). |
| 1.5 | Decide what the demo controls; ask the lecturer for the page limit, the hand-in time and whether questions count in the 10 minutes | Dec 27, 2026 | Not started | `docs/STATUS.md` names one command per gesture or says "display only", and shows the lecturer's answers or "asked, no answer yet". |
| 1.6 | Write exact library versions into `requirements.txt` | Dec 27, 2026 | Done | After a fresh install on Python 3.13, all ten test files end with "All checks passed." (finished Dec 26, 2026, by Orhun). |
| 1.7 | Compare our filter with the lecture filters (change 6) | Dec 28, 2026 | Not started | `evaluation/evaluate_smoothing.py` prints shaking removed and delay for all six filters, for near and for far clips, and saves the Fourier picture. |
| 1.8 | Swipe classifier (change 3) | Dec 29, 2026 | Not started | `recognition/dynamic_classifier.py` prints found, missed, false, precision and recall for each person, with that person left out of the training. |
| 1.9 | One matrix and a mirror step (change 9) | Dec 30, 2026, 18:00 | Not started | A new check in `tests/test_landmark_features.py` shows that the matrix gives the same numbers as before on every recorded frame. |
| 1.11 | Draft report Section 4, Methodology | Jan 1, 2027 | Not started | `docs/report/04_methodology.md` has every subsection written and every gap on its list closed. |
| 1.12 | Assemble the report and do the final check | Jan 3, 2027 | Not started | One PDF holds all sections, no `[TBD` is left in it, and each reader has confirmed their sections. |
| 1.13 | Hand in the report | Jan 4, 2027 | Not started | The hand-in confirmation is posted in the group chat. |
| 1.14 | Slides 2 and 3 with speaker notes | Jan 6, 2027, 14:00 | Not started | Both slides are in the deck and the notes read aloud in 2.25 minutes. |

### 1.6 Exact library versions

- **File:** `requirements.txt`
- **Written:** mediapipe==1.5.0, scikit-learn==1.10.0, numpy==2.5.5, opencv-python==5.1.0.95, pyautogui==0.9.54, matplotlib==3.11.2, for Python 3.13. These are the newest stable versions on Dec 26, 2026. Orhun decided this instead of Python 3.10 with older versions.
- **Why:** Everyone gets the same numbers. `tests/test_calibration.py` failed with scikit-learn 1.9.1, because it searched for a data split that newer versions do not give. The test now builds that split itself.
- **Limits:** Tested with Python 3.13.11, without a camera. The old clips are from before this change; the pilot of Nov 24 lists mediapipe 1.2.3. Nobody has checked if 1.5.0 gives the same hand points.

### 1.7 Filter comparison (change 6)

- **File:** `evaluation/evaluate_smoothing.py`, about 45 new lines
- **Input:** Still clips and swipe clips. Today the script reads only u99; add the far clips of all people.
- **Output:** One row per filter: average of 3 frames, average of 5, median of 5, low-pass 1 Hz, low-pass 4 Hz, 1 euro. Also the Fourier picture as `docs/figures/fig_fourier.png`.
- **Settings:** 1 euro filter with minimum cut-off 0.5 Hz, β = 0.02 and derivative cut-off 1 Hz
- **Limits:** A calmer hand does not mean that we find more swipes. Do not claim that.

### 1.8 Swipe classifier (change 3)

- **File:** New file `recognition/dynamic_classifier.py`, about 80 lines
- **Input:** Every movement in a clip, as smoothed points from `runtime/live_pipeline.py`. Training examples are swipes, still clips and, from Dec 28, "no gesture" clips.
- **Steps:** Take the path of the palm centre. Subtract its start and divide by the hand size. Squeeze it into 16 points with linear interpolation. Train an SVM with the classes left, right and "not a swipe".
- **Output:** Found, missed, false, precision and recall for each person. A swipe is found if the label is right and the IoU in time is above 0.5.
- **Compare with:** Today's swipe finder: 23 of 45 swipes and no false one in still clips
- **Limits:** Only 45 valid swipes exist today, and 21 of them were made with the wrist. Train again after the new recordings.

### Hand-off to Orhun: swipe classifier, Dec 29, 2026

Orhun needs it for the final demo (task 2.9). Hand over the merged file and this planned command. The output file name contains the classifier and the number of points. $d is today's date; the runbook shows how to set it.

```
.venv\Scripts\python.exe recognition/dynamic_classifier.py > "docs/results/e5_swipes_svm_16points_$d.txt"
```

### 1.9 One matrix and a mirror step (change 9)

- **Files:** `processing/landmark_features.py`, `processing/hand_features.py`, `tests/test_landmark_features.py`
- **Steps:** Write the two scalings and the shift as one 3×3 matrix. Add a step that flips a mirrored hand.
- **Limits:** The mirror step changes the inputs of the SVM on the 63 raw numbers. Keep it switchable, so that E1 can compare both.

## Orhun Sezgin: lead, static gestures, safety checks and live demo

As the lead, Orhun keeps the dates, merges the pull requests and freezes the code. Every official run waits for the code freeze. This area also turns points into gesture names, stops false commands and connects everything to the camera. The small-sample run needs the evaluation script, and E9 and the presentation need the live demo.

| # | Task | Due | Status | Done when |
|---|---|---|---|---|
| 2.1 | First prototype with skin colour and contours | – | Done | `classical_baseline/` runs (finished Oct 28, 2026). |
| 2.2 | Rotation-independent features, rule baseline and first E1 run | – | Done | The pilot result is saved in `docs/results/` (finished Nov 23, 2026). |
| 2.3 | Calibration and false-trigger prevention on recorded clips | – | Done | `recognition/calibration.py` and `runtime/trigger_gate.py` run on clips (finished Nov 23, 2026). |
| 2.4 | Fix the thumb rule (change 1) | Dec 27, 2026 | Not started | In test 1 of `evaluation/evaluate_static.py`, the "rules" row shows no wrong answers, and `tests/test_static_classifiers.py` passes. |
| 2.5 | Safety check: two classifiers must agree (change 2) | Dec 27, 2026 | Not started | A new check in `tests/test_live_pipeline.py` shows that a frame on which the two disagree gives "no gesture". |
| 2.6 | Evaluation for several people and for blocks A to D | Dec 28, 2026 | In progress | One command prints the share of clips right for every method, with each person left out in turn, and compares block A with B, C and D. On today's clips the rules get 138 of 138. |
| 2.7 | Live demo, first version (change 4) | Dec 29, 2026 | Not started | `runtime/live_demo.py` opens the camera and shows the three levels, using today's swipe finder. |
| 2.8 | Brighten dark pictures (change 5) | Dec 30, 2026, 12:00 | Not started | On a dark video of Orhun's own hand, the script prints in how many frames MediaPipe finds the hand with and without brightening. |
| 2.9 | Live demo, final version with swipe classifier and timer | Dec 30, 2026, 20:00 | Not started | It survives two minutes of normal hand movement without a false command, and prints the median time for MediaPipe and for the whole frame. |
| 2.10 | Draft report Section 5, Experiments and results | Jan 2, 2027, 12:00 | Not started | Every number in `docs/report/05_experiments.md` matches a row in the run log. |
| 2.11 | Film a backup video of the demo | Jan 6, 2027, 12:00 | Not started | A video of at most 90 seconds shows all seven gestures and plays without internet. |
| 2.12 | Slides 6 and 7 with speaker notes | Jan 6, 2027, 14:00 | Not started | Both slides are in the deck and the notes read aloud in 2.5 minutes. |
| 2.13 | Merge everything and freeze the code (was task 1.10) | Dec 30, 2026 | Not started | Every pull request is merged or listed as cut in `docs/STATUS.md`, and all test files pass on main. |

### 2.4 Thumb rule (change 1)

- **File:** `recognition/rule_classifier.py`, line 52
- **Step:** Change the first 1 of the open palm to None. The thumb then does not matter.
- **Effect:** We tried it on Dec 26. With each of the six people left out in turn, the rules get 138 of 138 clips right instead of 118.
- **Limits:** We found this on the same clips. Only new recordings can confirm it.

### 2.5 Two classifiers must agree (change 2)

- **File:** `runtime/live_pipeline.py`, line 103, about 3 lines, and a new check in `tests/test_live_pipeline.py`
- **Step:** Ask the SVM and the rules. If the names differ, answer "no gesture" with confidence 0.
- **Limits:** The confidence values of SVM and rules are not on the same scale. Keep the SVM value.

### 2.6 Evaluation for several people and blocks

- **Why:** Today no script can answer E1 or E5 for several people, or E6 to E8 at all. The course plan does not mention this gap.
- **File:** `[ASSUMPTION]` new file `evaluation/evaluate_people.py`. The helper `leave_one_user_out` already exists in `data_tools/dataset_loader.py`.
- **Input:** All clips without an ERROR. Test people are u03 to u08 and new people. u99 is only ever used for training.
- **Output:** Clips right, precision and recall per method and person; the same for blocks A, B, C and D
- **Settings:** For E1 and E5, only block A of the test person. For E6 to E8, the same model, tested on each block. Old clips with mixed conditions belong to no block; report them on their own.
- **Also:** Let `evaluation/evaluate_triggers.py` train on several people. Today it trains on u99 only.
- **Limits:** The split in Section 3.4 of the report also names a validation person. Choose thresholds on that person, never on the test person.

### Hand-off to Murathan: evaluation script, Dec 28, 2026

Planned commands for E1, E5 and E6 to E8. If the options change, Orhun updates this plan and the runbook on the same day.

```
.venv\Scripts\python.exe evaluation/evaluate_people.py --test-block A > "docs/results/e1_e5_static_people_blockA_$d.txt"
.venv\Scripts\python.exe evaluation/evaluate_people.py --compare-blocks > "docs/results/e6_e7_e8_blocks_$d.txt"
```

### 2.7 and 2.9 Live demo (change 4)

- **File:** New file `runtime/live_demo.py`
- **Input:** The webcam at 640 × 480 and `models/hand_landmarker.task`
- **Output:** A window with the three levels. Low: picture and brightness. Mid: 21 points, a box and a straightened hand picture. High: gesture, score and last command.
- **Steps:** Start with today's swipe finder. Put in the swipe classifier on Dec 30. Add a timer around MediaPipe for E9.
- **Settings:** The values in `runtime/trigger_gate.py`: 3 frames, 0.5 s for the open palm, 0.7 to start, 0.5 to hold, 1 s pause
- **Limits:** Rules that count frames react slower on a slow camera. Write the frame rate on the screen.

### Hand-off to Murathan: live demo, Dec 30, 2026, 20:00

Planned command for E9. It must run on an idle computer:

```
.venv\Scripts\python.exe runtime/live_demo.py --timing "docs/results/e9_timing_$d.txt"
```

### 2.8 Brighten dark pictures (change 5)

- **File:** New file `processing/frame_quality.py`, about 25 lines
- **Input:** One camera picture. For the test: dark videos of your own hand, recorded with `--save-video` and a separate user id
- **Steps:** Make a histogram, take the average brightness and use gamma correction if the picture is too dark
- **Output:** The picture for MediaPipe, and the average brightness for the screen
- **Settings:** Brightness limit and gamma: `[TBD: Orhun, chosen on the test videos]`
- **Limits:** Never commit the videos, because faces are visible. Do not change the recorder, or old and new clips cannot be compared.

### Hand-off to Murathan: frozen code, Dec 30, 2026, 22:00

The official runs need one fixed version. Orhun posts the commit from this command in the group chat:

```
git rev-parse --short HEAD
```

## Berzan Tan: recordings, swipe finder and slide deck

This area brings the data. It is the biggest risk of the project, because E3 to E8 cannot be answered without the new clips. This area also holds the deck file.

| # | Task | Due | Status | Done when |
|---|---|---|---|---|
| 3.1 | Recording protocol with four blocks | – | Done | It is written in Section 3.3 of the progress report (finished Nov 27, 2026). |
| 3.2 | Swipe segmentation on recorded clips | – | Done | `tests/test_segmentation.py` passes (finished Nov 25, 2026). |
| 3.3 | Recording calendar | Dec 27, 2026, 12:00 | Not started | Every participant has a user id, a time slot, a block order and a number of clips per gesture. |
| 3.4 | First recordings: two people, all four blocks | Dec 28, 2026 | Not started | For both people `data_tools/validate_dataset.py` lists clips of all eight labels and no new ERROR line, and the condition table shows all four blocks. |
| 3.5 | Use the lecture names in the code (change 8) | Dec 28, 2026 | Not started | `data_tools/dataset_loader.py` still keeps 7687 of 9096 frames on today's clips, and `recognition/train_static.py` prints precision next to recall. |
| 3.6 | Let Otsu pick the swipe threshold (change 7) | Dec 29, 2026 | Not started | `evaluation/evaluate_thresholds.py` prints Otsu's threshold and the swipes found with it and with 1.0. |
| 3.7 | All recordings | Dec 30, 2026, 18:00 | In progress | Every participant has all four blocks with all eight labels, u03 to u06 have new arm swipes, and the validator shows no new ERROR line. |
| 3.8 | Draft report Section 3, Dataset | Dec 31, 2026 | Not started | The clip table in `docs/report/03_dataset.md` matches the output of the validator. |
| 3.9 | Draft report Section 8 and the AI declaration | Jan 2, 2027, 12:00 | Not started | Each of the four members has confirmed their own entry. |
| 3.10 | Deck skeleton | Jan 5, 2027, 12:00 | Not started | The deck file has nine titled slides, each with its owner's name. |
| 3.11 | Slides 4 and 5 with speaker notes | Jan 6, 2027, 14:00 | Not started | Both slides are in the deck and the notes read aloud in 1.75 minutes. |
| 3.12 | Freeze the deck | Jan 6, 2027 | Not started | The final file and the backup video are on two computers, and nobody edits them after this time. |

### 3.3, 3.4 and 3.7 Recordings

- **Who:** u03 to u08 again, with their old ids, and new people with new ids. u04 is recorded with the right hand.
- **What:** Four blocks per person. A: plain, bright, near. B: cluttered. C: dim. D: far. Only one thing changes each time.
- **How many:** Full: 36 clips per block and 144 per person. That is at least 13 minutes of pure recording with the countdown. `[ASSUMPTION]` Short version: 2 clips per pose, 2 per swipe and 4 "no gesture" clips per block, so 72 per person.
- **Swipes:** Wait half a second. Move the whole forearm sideways by at least one hand size, come back once, then stay still. No wrist flick.
- **"No gesture":** Normal life: scratch your head, reach for the keyboard, wave, rest your hand.
- **Output:** `data/landmarks/<user>/<gesture>.json`
- **Limits:** Ask for consent first. Store no names. Write in the calendar only user ids.

Record one gesture in one block. Change the words to fit:

```
.venv\Scripts\python.exe data_tools/record_landmarks.py --user u03 --gesture fist --background plain --lighting bright --distance near
```

### Hand-off to Murathan and all: recordings, Dec 28 and Dec 30, 2026

Two people are ready on Dec 28, and everyone on Dec 30 at 18:00. The new clips are in `data/landmarks/`, in a pull request that holds nothing else. Berzan runs this command and posts its last lines in the group chat:

```
.venv\Scripts\python.exe data_tools/validate_dataset.py
```

Three ERROR lines are known today: u07 swipe left 5 and 6, and u99 swipe right 5. Any other ERROR means: record that clip again.

### 3.5 Lecture names in the code (change 8)

- **Files:** `data_tools/dataset_loader.py`, lines 121 and 122; `recognition/train_static.py`, function `print_confusion`
- **Steps:** Use `cv2.erode` for the calm-frame step. Print precision next to recall.
- **Limits:** The number of frames kept must not change.

### 3.6 Otsu threshold (change 7)

- **File:** New file `evaluation/evaluate_thresholds.py`, about 70 lines
- **Input:** The palm speeds of all clips
- **Output:** Otsu's threshold, and the swipes found with it and with 1.0
- **Settings:** Use the logarithm of the speed. On the plain speed Otsu gives a worse cut, says the course plan.
- **Limits:** It supports our choice of 1.0. It does not improve the result.

## Murathan Türksoy: official runs, report and references

This area makes the numbers official and leads the text of the report. After the code freeze Murathan runs everything and changes no code. Sections 5 to 7 and the slides wait for these numbers.

| # | Task | Due | Status | Done when |
|---|---|---|---|---|
| 4.1 | Literature review | – | Done | Section 2 of the progress report is written (finished Nov 23, 2026). |
| 4.2 | Find out the background of u03 to u06 and the hand of u04 | Dec 27, 2026, 12:00 | In progress | `docs/STATUS.md` states both answers, and names what must be corrected: the labels in the files or the text of the report. |
| 4.3 | References complete | Dec 27, 2026 | Not started | Every entry in `docs/report/references.md` has been opened, is cited in the text, and has a working link. |
| 4.4 | Draft report Sections 1 and 2 and the table "Course methods in our system" | Dec 28, 2026 | Not started | Both files have no gap left on their list, and each table row names a method, a place in the code and a lecture slide. |
| 4.5 | Template matching with the ratio test (change 10) | Dec 29, 2026 | Not started | `recognition/train_static.py` prints a row for template matching next to the SVM. |
| 4.6 | Small-sample run | Dec 30, 2026, 12:00 | Not started | Every command in `docs/RUNBOOK.md` ran on the clips of the first two people, and each check passed or has a named person who fixes it. |
| 4.7 | Full runs, part 1: E1, E2 and E5 | Dec 31, 2026 | Not started | Each output file is in `docs/results/` and has a row in the run log with commit, command and main numbers. |
| 4.8 | Full runs, part 2: E3, E4, E6, E7, E8 and E9 | Jan 1, 2027, 18:00 | Not started | Each output file is in `docs/results/` and has a row in the run log with commit, command and main numbers. |
| 4.9 | Draft the abstract and report Sections 6 and 7 | Jan 2, 2027, 20:00 | Not started | Every number in the three files also stands in Section 5. |
| 4.10 | Slides 1, 8 and 9 with speaker notes | Jan 6, 2027, 14:00 | Not started | The three slides are in the deck and the notes read aloud in 2.5 minutes. |
| 4.11 | Number check of the deck | Jan 6, 2027, 18:00 | Not started | Every number on a slide is ticked off against the report handed in on Jan 4. |

### 4.2 Two questions about old clips

- **Background:** The report says u03 to u06 had a plain background. All 121 clips are labelled "cluttered". The commit that added them says "plain". Ask the four people.
- **Hand of u04:** The classifier on raw coordinates gets 11 of 25 clips right as recorded, and 25 of 25 when we mirror them. Ask u04 which hand it was.
- **Output:** Two sentences in `docs/STATUS.md`. Berzan corrects the labels if they are wrong.

### 4.5 Template matching (change 10)

- **File:** `recognition/train_static.py`, about 8 lines
- **Steps:** Average the features of each gesture. The closest average wins. Print the ratio of the best to the second-best distance.
- **Limits:** This is the first thing we cut. Finish it before the code freeze.

### 4.6 to 4.8 Official runs

- **File:** `docs/RUNBOOK.md` has every command, the output file and the check.
- **Input:** The frozen commit from Orhun and all recordings from Berzan
- **Output:** One text file per run in `docs/results/`, and one row per run in the run log
- **Order:** First the validator and the loader. Then E1, E2 and E5 on Dec 31. Then E3, E4, E6, E7, E8 and E9 on Jan 1.
- **If a run fails:** Send the last 20 lines to the group chat. Do not change code.

### Hand-off to Orhun and all: numbers, Dec 31, 2026 and Jan 1, 2027, 18:00

Murathan posts the names of the new files. This command lists them:

```
git status --short docs/results
```

## The nine slides

| # | Slide | Owner and speaker | First draft | Final |
|---|---|---|---|---|
| 1 | The problem: hands-free control and false commands | Murathan | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 2 | From pixels to meaning: low, mid and high level | Abidin | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 3 | Cleaning a row of frames: filter, erosion, normalisation | Abidin | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 4 | Our recordings: people, blocks and "no gesture" | Berzan | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 5 | Finding a swipe: out and back | Berzan | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 6 | Naming a hand shape: 29 numbers, SVM and rules | Orhun | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 7 | Live demo | Orhun | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 8 | Results for new people and for blocks A to D | Murathan | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |
| 9 | What does not work yet, and conclusion | Murathan | Jan 5, 2027, 22:00 | Jan 6, 2027, 14:00 |

The speaking times, the slide schedule, the report plan and the run log are in the Word plan.
