# Runbook

How to run the project, step by step. Murathan does the official runs. All commands are for Windows PowerShell and start in the project folder.

This file lists only commands that exist today. Missing ones are in the last table, with the task that brings them.

**If something fails:** send the last 20 lines to the group chat. Do not change code.

## Before every official run

1. Open PowerShell in the project folder and run these two lines. They set the date for the file names, and they make `>` save plain text files:

   ```
   $d = Get-Date -Format yyyy-MM-dd
   $PSDefaultParameterValues['Out-File:Encoding'] = 'utf8'
   ```
2. Check the commit: `git rev-parse --short HEAD`. It must be the commit that Orhun posted at the code freeze (Dec 30, 2026).
3. Check for local changes: `git status --short`. No `.py` or `.json` file may be listed.
4. Check the versions:

   ```
   .venv\Scripts\python.exe -c "import sklearn, mediapipe, numpy; print(sklearn.__version__, mediapipe.__version__, numpy.__version__)"
   ```

   It must print `1.10.0 1.5.0 2.5.5`. If not, do steps 2 and 3 of "One-time setup" again.
5. Run all tests:

   ```
   Get-ChildItem tests\test_*.py | ForEach-Object { .venv\Scripts\python.exe $_.FullName | Select-Object -Last 1 }
   ```

   **Pass:** "All checks passed." once for each test file, eleven times today. A yellow or red WARNING line in between is fine. **Fail:** any line that starts with FAIL.
6. Save the commit and the versions next to the results:

   ```
   git rev-parse HEAD > "docs/results/run_info_$d.txt"
   .venv\Scripts\python.exe -m pip freeze >> "docs/results/run_info_$d.txt"
   ```

## One-time setup

1. Install Python 3.13 (3.13.17 is the newest 3.13 release with a Windows installer on Dec 26, 2026).
2. Create the environment: `py -3.13 -m venv --clear .venv`. This also replaces an old `.venv`.
3. Install the libraries: `.venv\Scripts\python.exe -m pip install -r requirements.txt`. It installs the exact versions.
4. Check that `models/hand_landmarker.task` exists. If not, the README has the download link.
5. Let a plain `git push` work on new branches: `git config push.autoSetupRemote true`

## Record clips

Berzan plans the recordings. Record one gesture in one block, and change the words to fit:

```
.venv\Scripts\python.exe data_tools/record_landmarks.py --user u03 --gesture fist --background plain --lighting bright --distance near
```

| Block | --background | --lighting | --distance |
|---|---|---|---|
| A | plain | bright | near |
| B | cluttered | bright | near |
| C | plain | dim | near |
| D | plain | bright | far |

Gestures: `fist`, `open_palm`, `thumb_up`, `thumb_down`, `point`, `swipe_left`, `swipe_right`, `no_gesture`.

Keys: SPACE starts a clip, `v` shows the last clip, `q` quits. Check every session with step 1 of the next table. Never commit raw video.

## Official runs

Run the steps in this order. Every step writes one text file. The file name holds the settings that change the result.

| # | Command | Output | Check |
|---|---|---|---|
| 1 | `.venv\Scripts\python.exe data_tools/validate_dataset.py > "docs/results/validation_$d.txt"` | `docs/results/validation_$d.txt` | **Pass:** the only ERROR lines are the three known ones: `u07/swipe_left` clips 5 and 6, and `u99/swipe_right` clip 5. **Fail:** any other ERROR line. |
| 2 | `.venv\Scripts\python.exe data_tools/dataset_loader.py > "docs/results/loader_$d.txt"` | `docs/results/loader_$d.txt` | **Pass:** the first line says "skipped because of errors: none", and the line "static gestures with no data yet" is gone. **Fail:** otherwise. Today the line is still there, because there are no "no gesture" clips. |
| 3 | `.venv\Scripts\python.exe evaluation/evaluate_static.py --train-user u99 > "docs/results/e1_static_u99_$d.txt"` | `docs/results/e1_static_u99_$d.txt` | **Pass:** the parts 1) to 4) are all there, and the "rules" row in part 1 shows no wrong answers for the five hand poses. Entries that start with `no_gesture->` do not count. **Fail:** otherwise. Today the row shows 24 wrong frames, all of them `no_gesture->`. |
| 4 | `.venv\Scripts\python.exe recognition/static_classifier.py > "docs/results/e1_svm_raw63_u99_$d.txt"` | `docs/results/e1_svm_raw63_u99_$d.txt` | **Pass:** the parts 1) to 3) are all there. **Fail:** otherwise. |
| 5 | `.venv\Scripts\python.exe evaluation/evaluate_smoothing.py > "docs/results/e2_smoothing_$d.txt"` | `docs/results/e2_smoothing_$d.txt` | **Pass:** the last line starts with "Provisional choice". **Fail:** the last line says "No setting met the rule." |
| 6 | `.venv\Scripts\python.exe evaluation/evaluate_calibration.py --calib-clip 1 > "docs/results/e3_calibration_clip1_$d.txt"` | `docs/results/e3_calibration_clip1_$d.txt` | **Pass:** one block that starts with "===" for each person except u01, and no "PILOT MODE" line. Today that is seven blocks. **Fail:** otherwise. |
| 7 | `.venv\Scripts\python.exe evaluation/evaluate_triggers.py --model svm --train-user u99 > "docs/results/e4_triggers_svm_u99_$d.txt"` | `docs/results/e4_triggers_svm_u99_$d.txt` | **Pass:** the line "Clips:" shows more than 0 no_gesture clips, and the last part gives minutes for them. **Fail:** 0 no_gesture. Today it is 0. |
| 8 | `.venv\Scripts\python.exe evaluation/evaluate_triggers.py --model rules --train-user u99 > "docs/results/e4_triggers_rules_u99_$d.txt"` | `docs/results/e4_triggers_rules_u99_$d.txt` | Same check as step 7. |
| 9 | `.venv\Scripts\python.exe evaluation/evaluate_dynamic_rules.py > "docs/results/e5_swipes_rules_amp05_$d.txt"` | `docs/results/e5_swipes_rules_amp05_$d.txt` | **Pass:** there is a line "Swipe clips: X of Y", and Y is the number of swipe clips in step 1 minus the swipe clips with an ERROR. Today it is 23 of 45. **Fail:** otherwise. |

After each step Murathan adds a row to the run log in the [plan and schedule](<Hand Gesture Recognition plan and schedule.docx>): date, commit, command, output file and main numbers.

## Small-sample run (task 4.6)

A test of every command before the official runs, on the clips of the first two people. It finds broken commands and bad clips while there is still time to fix them. Its numbers never go into the report.

**When:** as soon as the clips of u11 and u12 are on `main`. They are the first two people in [RECORDING_CALENDAR.md](RECORDING_CALENDAR.md). Do not wait for the other four.

**Differences from an official run:**

- Use the newest `main`, not the frozen commit, because the code is not frozen yet. Get it with `git pull --ff-only`.
- The output goes to its own folder, so it is never mixed up with official files.
- Nothing goes into the run log.

**Steps:**

1. Do steps 1, 3, 4 and 5 of "Before every official run". Then make the folder and save the commit:

   ```
   $o = "docs/results/small_sample_$d"
   New-Item -ItemType Directory -Force $o
   git rev-parse HEAD > "$o/run_info.txt"
   ```
2. Check each of the two people on their own:

   ```
   .venv\Scripts\python.exe data_tools/validate_dataset.py u11 > "$o/validation_u11.txt"
   .venv\Scripts\python.exe data_tools/validate_dataset.py u12 > "$o/validation_u12.txt"
   ```

   **Pass**, for each file:
   - the summary line says "0 errors";
   - the table "Clips per user and gesture" has a number in all eight columns, and there is no "Missing for" line;
   - "Clips per condition" lists four conditions, one for each block of the table in "Record clips".
3. Run steps 1 to 9 of "Official runs", with `$o` in place of `docs/results` in every file name, for example:

   ```
   .venv\Scripts\python.exe data_tools/validate_dataset.py > "$o/validation_$d.txt"
   ```

   Use the same check as in that table, with these changes for the new clips:
   - **Step 2:** the users list holds u11 and u12.
   - **Step 6:** there is a block for u11 and for u12.
   - **Step 7:** the line "Clips:" shows more than 15 no_gesture clips, because the 15 of u99 are no longer the only ones.
4. Fill in the table below. Leave nothing empty: each step passed, or it names the person who fixes it.
5. Commit the folder and this file. Send the table to the group chat.

**Who fixes a failed step:** the owner of the script ([ROLES.md](ROLES.md)). A bad clip is for Berzan, who records it again.

| Official step | Script | Owner | Result on Dec 31, 2026, commit `830d734` | Who fixes |
|---|---|---|---|---|
| – (step 2 above) | `data_tools/validate_dataset.py u11`, `u12` | Berzan | **Fail.** Both have 0 errors and all eight labels. But the four conditions are not blocks A to D: u11 has plain and cluttered, near and far, all bright, so block C (dim) is missing; u12 is cluttered in all clips, so blocks A, C and D are missing. u13 has the same problem as u12. | Berzan: check whether the labels or the recordings are wrong |
| 1 | `data_tools/validate_dataset.py` | Berzan | Pass: only the three known ERROR lines | – |
| 2 | `data_tools/dataset_loader.py` | Abidin | Pass: no clip skipped, u11, u12 and u13 are in the users list, no line "static gestures with no data yet" | – |
| 3 | `evaluation/evaluate_static.py` | Orhun | Pass: parts 1) to 4), all wrong answers of the rules start with `no_gesture->` | – |
| 4 | `recognition/static_classifier.py` | Orhun | Pass: parts 1) to 4) | – |
| 5 | `evaluation/evaluate_smoothing.py` | Abidin | **Fail.** Crashes in the FAR part with `LinAlgError: SVD did not converge` in `shift_delay`. Probably a swipe clip with frames without a hand: `palm_x` gives NaN there. See `stderr_step5.txt`. | Abidin |
| 6 | `evaluation/evaluate_calibration.py` | Orhun | Pass: ten blocks, one for each person except u01 and u09 (u09 has swipes only), no "PILOT MODE" | – |
| 7, 8 | `evaluation/evaluate_triggers.py` | Orhun | **Fail.** Both crash with `KeyError: 'u99/no_gesture.json#3'` in `analyse_all`: the loader gives the "no gesture" clips of u99, but `own_static` holds only the five poses. Not caused by the new clips. See `stderr_step7.txt`. | Orhun |
| 9 | `evaluation/evaluate_dynamic_rules.py` | Berzan | Pass: "Swipe clips: 39 of 96"; 96 = 99 swipe clips minus the 3 with an ERROR | – |

The output is in `docs/results/small_sample_2026-12-31/`. The two people have 32 clips each, not the 90 of the recording calendar; this is not a check of the runbook, but blocks B to D need it.

Commands that are still missing ("Not available yet") are tried in the official runs, once their owner adds them.

## Which steps can resume

- **Recording:** yes. New clips are added to the file. Start the same command again.
- **Steps 1 to 9:** no, but none of them needs it. Each took about a minute or less on Dec 26, 2026. Start a stopped step again; it replaces its own file from the same day.

## Not available yet

These commands do not exist. When a task is done, its owner adds the command here.

| For | What is missing | Command | Task | Due |
|---|---|---|---|---|
| E1, E5 | Several people, each left out in turn | `[TBD: Orhun]` | 2.6 | Dec 28, 2026 |
| E5 | Swipe classifier | `[TBD: Abidin]` | 1.8 | Dec 29, 2026 |
| E6, E7, E8 | Block A against blocks B, C and D | `[TBD: Orhun]` | 2.6 | Dec 28, 2026 |
| E7 | With and without brightening | `[TBD: Orhun]` | 2.8 | Dec 30, 2026, 12:00 |
| E9 | Live demo with a timer | `[TBD: Orhun]` | 2.9 | Dec 30, 2026, 20:00 |
| Section 4.5 | Otsu threshold | `[TBD: Berzan]` | 3.6 | Dec 29, 2026 |

Steps 3, 4, 7 and 8 train on u99 only. They are useful checks, but the final numbers for new people come from task 2.6.
