# 5 Experiments and results

> Draft of Dec 26, 2026 (Orhun, task 2.10), due Jan 2, 2027, 12:00

Only numbers from the run log may stand here.

## 5.1 Setup and measures

Partly covered. Precision, recall and the overlap in time (IoU) are missing.

## 5.2 E1: which classifier is best?

The progress report gives no numbers. Result: `[TBD: run log]`.

## 5.3 E2: which filter is best?

First look, one hand: 84% less shaking and 27 ms delay. Result with six filters, near and far: `[TBD: run log]`.

## 5.4 E3: does calibration help?

No numbers yet. Result: `[TBD: run log]`.

## 5.5 E4: do the checks stop false commands?

No numbers yet, because there are no "no gesture" clips. Result: `[TBD: run log]`.

## 5.6 E5: does it work for new people?

First look: 96 of 97 clips right for four people, and 23 of 45 swipes found for seven people. Result: `[TBD: run log]`.

## 5.7 E6, E7 and E8: background, light and distance

Nothing yet. Result for block A against B, C and D: `[TBD: run log]`.

## 5.8 E9: how fast is it?

About 1.9 ms per frame after MediaPipe, in one measurement. MediaPipe and the whole chain: `[TBD: run log]`.

## 5.9 Tried and rejected

New in the course plan: turning every hand upright, and a sliding window for swipes. The numbers come from quick checks and are not in the repository. Use them only if a saved script prints them.

## Gaps

- [ ] Fill every `[TBD: run log]`, and add a confusion matrix.
- [ ] Show the result of every person, not only the average.
- [ ] Correct the reason for the low score of u04. The report blames the tilt. When we mirror the clips, 25 of 25 are right instead of 11 of 25.
- [ ] Update the smoothing numbers. The command now gives 83% and 64% instead of 84% and 68%, because u99 has more clips.
- [ ] Write "138 of 138 clips from six people", never "100% accurate".
