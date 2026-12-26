# 4 Methodology

> Draft of Dec 26, 2026 (Abidin, task 1.11), due Jan 1, 2027

## 4.1 System overview

Already covered, with a pipeline figure. The draft in `docs/report_text/4_1_system_overview.md` is older and has numbers of one hand only.

## 4.2 Finding the hand points

Already covered.

## 4.3 Smoothing

Already covered: minimum cut-off 0.5 Hz, β = 0.02, derivative cut-off 1 Hz.

## 4.4 Normalisation

Already covered, with the formula.

## 4.5 Temporal segmentation

Already covered: start, turning point, end and rejection of a swipe.

## 4.6 Static classification

Already covered: SVM with RBF kernel, 28 numbers that do not change with rotation, the direction of the thumb, and the rules.

## 4.7 Swipe classification

Not in the progress report. It comes from task 1.8.

## 4.8 Calibration

Already covered, for recorded clips.

## 4.9 False-trigger prevention

Already covered.

## 4.10 Live system

Not in the progress report. It comes from task 2.9.

## Gaps

- [ ] Write low, mid and high level next to the boxes of Figure 1.
- [ ] Call 4.5 "temporal segmentation", not "image segmentation".
- [ ] Add the table "Course methods in our system" (Murathan, task 4.4).
- [ ] Describe changes 1, 2, 3 and 5, and the others that were not cut.
- [ ] Thumb rule: the code measures the distance from the thumb tip to the base of the index finger, not the bend of the thumb.
- [ ] End of a hold: fast movement ends it on the third bad frame in a row, not at once.
- [ ] The pause after a swipe also blocks a second swipe.
- [ ] Open palm: it waits 0.5 seconds in total, not 0.5 seconds extra.
- [ ] "All gestures are made with the right hand" may be wrong for u04 (task 4.2).
- [ ] Say "the same idea as in Canny" and "as in SIFT". Do not say that we use them.
