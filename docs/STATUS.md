# Status on Dec 27, 2026

One page in simple words. Everyone updates their own lines when a task starts or ends. All tasks and their status are in [TASKS.md](TASKS.md).

**Next deadlines:** report on Jan 4, 2027 and presentation on Jan 8, 2027 (10 minutes).

## Done

- We can record, check and load clips.
- Smoothing and normalisation work.
- The SVM and the rules can name the five hand poses on recorded clips.
- The swipe finder works on recorded clips, but it finds only 23 of 45 swipes.
- Calibration and safety checks run on recorded clips.
- The rules no longer miss open palms with the thumb held in. They still take some "no gesture" clips for a pose (24 wrong frames of u99).
- A new safety check can ask the SVM and the rules together. If they disagree, the answer is "no gesture". No script uses it yet.
- The literature review is written.
- The filter comparison and the swipe classifier are written (tasks 1.7 and 1.8).
- The questions about the old clips are answered (task 4.2).
- The code uses the lecture names: the calm training frames are chosen with `cv2.erode`, and the static trainer prints precision next to recall (task 3.5). The same 8096 of 10062 frames are kept as before.
- The references are complete: every entry was opened, is cited and has a working link (task 4.3).
- Report Sections 1 and 2 are drafted, and the table "Course methods in our system" is in `docs/report/04_course_methods.md` for Abidin to place in Section 4 (task 4.4).
- `recognition/static_classifier.py` compares template matching with the SVM on the same frames and prints the ratio test (task 4.5).
- The small-sample run on u11 and u12 is done (task 4.6). Six of nine steps pass. The table in `docs/RUNBOOK.md` names who fixes the rest.

## In progress

- **Recordings (Berzan).** We have 277 clips from eight people. Only u99 has "no gesture" clips (15), and the four blocks are not recorded. Six new people (u11 to u16) are recorded on Dec 30; the start time is not fixed yet, so the first two people may come after 12:00.
- **Evaluation for several people (Orhun).** The parts exist, but no script tests each person in turn.

## Blocked

| What | Waits for | Who must act | By |
|---|---|---|---|
| Experiments E3 to E8 | New recordings | Berzan | Dec 30, 2026, 18:00 |
| Experiments E1, E5, E6, E7 and E8 | The evaluation for several people | Orhun | Dec 28, 2026 |
| Experiment E9 | The live demo | Orhun | Dec 30, 2026, 20:00 |
| Experiment E2 (official step 5) | `evaluate_smoothing.py` crashes on the new clips (small-sample run) | Abidin | Before the code freeze |
| Experiment E4 (official steps 7 and 8) | `evaluate_triggers.py` crashes on the "no gesture" clips of u99 (small-sample run) | Orhun | Before the code freeze |
| Experiments E6 to E8 | u11 and u12 are not recorded in blocks A to D (small-sample run) | Berzan | Before the official runs |

## Answers we still need

| Question | Who asks | By | Answer |
|---|---|---|---|
| Which background did u03 to u06 have? The report says plain, the files say cluttered. | Murathan | Dec 27, 2026, 12:00 | Cluttered, as Murathan remembers. The labels in the files are right; the report text must be corrected (Sections 3.3, 5.2 and 8.1 of the progress report, and `docs/report/03_dataset.md`). |
| Did u04 use the left hand? The recorded hand looks mirrored. | Murathan | Dec 27, 2026, 12:00 | No, the right hand, as Murathan remembers. The clips store no hand, so no label changes. The report text must be corrected: Section 5.2 of the progress report blames the tilt of the hand, but mirroring gives 25 of 25. Why the points look mirrored is unknown. |
| What does the demo control? Suggestion: slides, with swipes for next and previous. | Abidin | Dec 27, 2026 | Decided on Dec 26: slides and device control. See "Demo commands" below. |
| What are the page limit and the hand-in time? Do questions count in the 10 minutes? | Abidin | Dec 27, 2026 | Answered on Dec 27, says Abidin: nothing we have to follow. |
| Who is recorded, and with how many clips per gesture? | Berzan | Dec 27, 2026, 12:00 | Six new people, u11 to u16, on Dec 30. 90 clips each: block A with 4 per pose and swipe and 8 "no gesture", blocks B to D with 2, 2 and 4. u03 to u08 are not recorded again. See `docs/RECORDING_CALENDAR.md`. |

## Demo commands

| Gesture | Command |
|---|---|
| Swipe left | Next slide |
| Swipe right | Previous slide |
| Thumb up | Volume up |
| Thumb down | Volume down |
| Fist | Leave the slide show (Esc) |
| Point | Scroll down |
| Open palm | No command, display only |

## Next

| Who | First task | Due |
|---|---|---|
| Abidin | 1.11 Draft report Section 4, Methodology | Jan 1, 2027 |
| Orhun | 2.6 Evaluation for several people | Dec 28, 2026 |
| Berzan | 3.3 Recording calendar | Dec 27, 2026, 12:00 |
| Murathan | 4.7 Full runs, part 1: E1, E2 and E5; waits for the code freeze | Dec 31, 2026 |

## Cut so far

- The guided live calibration.
- One matrix and a mirror step (change 9, task 1.9). Abidin decided on Dec 27, 2026 that we do not need it.
