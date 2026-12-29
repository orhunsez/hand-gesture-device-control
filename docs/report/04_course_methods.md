# Table: Course methods in our system

> Draft of Dec 28, 2026 (Murathan, task 4.4), for Section 4 of the final report (Abidin places it)

Listing image processing methods and their properties is a learning outcome of the course (L1, slide 8). Each row names a method, the lecture slide it comes from, the place in our code where it is used, what it does for us and where it fails. Line numbers are those of `main` on Dec 28, 2026; they change when the code changes, so check them again after the code freeze. "L5, slide 17" means lecture 5, slide 17.

| Method | Lecture | Where in our code | What it does for us | Where it fails |
|---|---|---|---|---|
| Low, mid and high level | L1, slide 30 | `data_tools/record_landmarks.py:224-229` (picture to points); `runtime/live_pipeline.py:96-104` (points to gesture) | Separates what MediaPipe does (picture to 21 points) from our own work (points to gesture) | We have no low-level step on pixels of our own yet. |
| Pretrained convolutional neural network | L9, slide 20 | `data_tools/record_landmarks.py:224-229`, MediaPipe Hand Landmarker | Gives 21 hand points per frame, without depending on skin colour | We cannot retrain it; its mistakes go into every later step. |
| Thresholding | L3, slide 9 | `data_tools/dataset_loader.py:124` (calm frames); `recognition/dynamic_classifier.py:71` (moving frames) | Splits the frames into calm and moving by the speed of the palm | The thresholds were chosen by hand on the clips of one person. |
| Erosion | L11, slide 9 | `data_tools/dataset_loader.py:125-126` (`cv2.erode`), a window of 5 frames | Keeps only frames inside a calm stretch, so training frames are really still | It looks at later frames, so it works on recorded clips only, not live. |
| Closing | L11, slides 28 to 31 | `recognition/dynamic_classifier.py:72-74` (`cv2.MORPH_CLOSE`) | Fills the short stop at the turning point, so both strokes of a swipe stay one movement | A pause longer than 0.5 s splits a swipe in two. |
| Median filter | L5, slide 17 | `runtime/live_pipeline.py:67`, over the last 10 frames | One wrong hand size does not disturb the speed | The size reacts late when the hand really comes closer or moves away. |
| First derivative | L5, slides 28 and 47 | `runtime/live_pipeline.py:72` | The speed of the palm in hand sizes per second | A derivative makes noise worse, so the points must be smoothed first. |
| Low-pass filter (1 euro filter) | L6, slides 23 to 27 | `processing/landmark_smoothing.py:75-77` | Removes shaking; its cut-off rises when the hand moves fast, so the delay stays short | A calmer hand does not mean that more swipes are found. |
| Averaging and median filters, compared | L3, slide 24; L5, slide 17 | `evaluation/evaluate_smoothing.py:59-66` | Shows how our filter compares with the lecture filters (experiment E2) | Averages and the median count frames, so their delay in milliseconds depends on the frame rate of the clip (15 to 30 frames per second). |
| Fourier transform | L6, slides 12 and 13 | `evaluation/evaluate_smoothing.py:200-201` (`np.fft.rfft`) | Shows that shaking is fast and a swipe is slow, in `docs/figures/fig_fourier.png` | Used only to explain the filters, not in the live system. |
| Double threshold (the same idea as in Canny) | L5, slide 63 | `runtime/trigger_gate.py:115` (0.7 to start), `:130` (0.5 to hold) | A gesture is harder to start than to keep, so a flickering hold does not give two commands | The two values were set by hand, not learned. |
| Scaling and translation | L12, slides 8 and 22 | `processing/landmark_features.py:55-60` | The points no longer depend on where the hand is or how far it is from the camera | Rotation is kept on purpose, because thumb up and thumb down differ only by it. |
| Matrix composition in homogeneous coordinates | L12, slide 24 | `recognition/dynamic_classifier.py:89-90` | Moves the palm path to its start and scales it by the hand size in one 3×3 matrix | – |
| Mirroring | L12, slide 16 | `recognition/dynamic_classifier.py:117-120` | Every training path is also used mirrored, so left and right swipes have the same number of examples | Added after the first results on the same clips; new recordings must confirm it. |
| Linear interpolation (the 1-D form of bilinear interpolation) | L12, slides 48 and 49 | `recognition/dynamic_classifier.py:91-92` | Squeezes every palm path into 16 points, whatever its length | Fine details of a long, slow movement are lost. |
| Feature descriptor | L8, slides 5 and 7 | `processing/hand_features.py:105-115` | 28 numbers that stay the same when the hand moves, grows or turns, plus the direction of the thumb | Unlike SIFT, we do not turn the hand upright, because then thumb up and thumb down look the same. |
| Support vector machine | L8, slide 29 | `recognition/train_static.py:36-38` (poses); `recognition/dynamic_classifier.py:147` (swipes) | Learns the gestures from our own small dataset | It knows only the gestures it was trained on and calls almost any still hand one of them. |
| Template matching | L7, slide 38 | `recognition/train_static.py:123-140` | One average hand per gesture; the closest average wins. A simple method to compare the SVM with | One average cannot hold a gesture that looks different from person to person. Numbers: `[TBD: official run of train_static.py, Section 5]`. |
| Ratio test | L8, slide 14 | `recognition/train_static.py:140` | Distance to the best template divided by distance to the second best; near 1 means two gestures fit about equally well | The test only shows that an answer is unsure. We use no ratio threshold to reject a frame. |
| False positives | L8, slide 11 | `runtime/live_pipeline.py:101-103` | The SVM and the rules must agree, otherwise the frame is "no gesture" | No script uses this check yet (`docs/STATUS.md`, Dec 27, 2026). |
| Intersection over union | L8, slide 24 | `recognition/dynamic_classifier.py:111-114`, `:166` | A swipe counts as found only if its label is right and its time overlaps the true one by more than 0.5 | The true start and end are found automatically from the same points, not marked by hand. |
| Precision and recall | L8, slide 25 | `recognition/dynamic_classifier.py:176-177` (swipes) | Counts found, missed and false swipes for each person | For the poses, `recognition/train_static.py` prints recall only, until task 3.5 adds precision. |

## Planned rows

These methods are planned but not yet in the code. Add a row when the code exists, and remove the method from this list.

- Otsu's threshold on the logarithm of the speed (L10, slides 13 to 16 as the course plan says; the slide numbers in `lectures_md/lect10.md` are unclear, so check them; L3, slides 12 to 14): task 3.6, Berzan.
- `cv2.erode` in place of the window sum in the loader (L11, slide 9), and precision for the poses (L8, slide 25): task 3.5, Berzan.
- Histogram and gamma correction of dark pictures (L4, slide 2; L3, slides 15 to 23): task 2.8, Orhun.
- Box, label and score in the live window (L8, slide 22), and a straightened hand picture (L12, slides 40 to 49): tasks 2.7 and 2.9, Orhun.
