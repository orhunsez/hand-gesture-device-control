# 4 Methodology

> Draft of Jan 1, 2027 (Abidin, task 1.11)

## 4.1 System overview

The system recognises gestures in a chain of stages (Figure 1). MediaPipe first reduces the camera picture to 21 hand points, and all later stages work only with these points. We chose points instead of pixels because pixel-based methods change with lighting, background and skin tone, which are the factors we want to test. The input also becomes much smaller: 63 numbers per frame (21 points with x, y and z) instead of the 921,600 values of a 640 × 480 colour picture.

The chain has the three levels of image processing (L1). The low level is the camera picture. The mid level turns the picture into 21 points, which are then smoothed and normalised. The high level names the gesture and decides whether it becomes a command. MediaPipe is pretrained and is not our contribution; everything after it is our own code.

After smoothing and normalisation the chain splits into two branches. The static branch names a hand pose in a single frame. The dynamic branch finds a movement in the stream of frames (Section 4.5) and names it (Section 4.7). Both branches end in the false-trigger prevention (Section 4.9). Calibration is designed to run once at the start and sets thresholds (Section 4.8).

Figure 1 (drawn in `report/sections/04_methodology.tex`): camera picture (low level) → 21 points, smoothing, normalisation (mid level) → static branch and dynamic branch, false-trigger prevention, command (high level).

## 4.2 Finding the hand points

We use the MediaPipe Hand Landmarker (Tasks API) in video mode with at most one hand (Google, Hand Landmarker guide). It returns the x, y and z coordinates of 21 points; x and y are relative to the width and height of the picture, and z is the depth relative to the wrist. The network is pretrained and we do not retrain it. A frame without a detected hand is stored as empty and is never filled with invented values. The picture is not mirrored before it is given to the model; only the preview that the user sees is mirrored, so x increases towards the right of the camera picture. The hand side that MediaPipe reports is not used, and the clips do not store which hand was used.

## 4.3 Smoothing

Even a still hand gives points that shake from frame to frame, and later stages could take this shaking for a movement. Every coordinate of the raw points is therefore smoothed with the 1 euro filter (Casiez et al., 2012), which changes its strength with the speed of the hand:

$$ f_c = f_{c,\min} + \beta \, |\dot{x}| , \qquad \alpha = \frac{1}{1 + \tau / T_e} , \qquad \tau = \frac{1}{2 \pi f_c} $$

$$ \hat{x}_t = \alpha x_t + (1 - \alpha) \hat{x}_{t-1} $$

Here f_c is the cut-off frequency, ẋ the smoothed speed of the coordinate and T_e the time between two frames. A slow hand gives a low cut-off and strong smoothing; a fast hand gives a high cut-off and little delay. The filter uses only past frames, works in pixel units and starts again after a frame without a hand. The parameters are a minimum cut-off of 0.5 Hz, β = 0.02 and a derivative cut-off of 1 Hz. They were chosen on the clips of one person (u99).

We compare it with five filters from the course: the average of 3 and of 5 frames, the median of 5 frames and a low-pass filter at 1 Hz and at 4 Hz (experiment E2). The measures are the shaking that is removed, the delay as the best-fitting time shift, and how much a swipe is flattened. A Fourier transform shows that shaking is fast and a swipe is slow. The results are in Section 5.

## 4.4 Normalisation

MediaPipe divides x by the width and y by the height of the picture, so equal steps have different lengths on a 4:3 camera. The coordinates are therefore first converted to pixel units. Then the wrist (point 0) is moved to the origin and all coordinates are divided by the hand size, the distance from the wrist to the base of the middle finger (point 9) in the picture plane:

$$ q_i = \frac{p_i - p_0}{\lVert p_9 - p_0 \rVert} , \qquad i = 0, \dots, 20 $$

The result does not depend on where the hand is or how far it is from the camera. Rotation is deliberately kept, because thumb up and thumb down differ only in orientation. The same function builds the training data and runs on the live stream.

## 4.5 Temporal segmentation

Static gestures and swipes need different segmentation in time.

For a static gesture the hand has to be still. A frame is calm when the speed of the palm centre is at most 0.3 hand sizes per second and the mean change of the normalised points since the previous frame is at most 0.02 hand sizes. The palm centre is the mean of points 0, 5, 9, 13 and 17, and the hand size used for the speed is its median over the last 10 frames. For the training data, only frames inside a calm stretch are kept: the calm flags are eroded with a window of 5 frames (`cv2.erode`). This window also looks at later frames, so it is used only on recorded clips.

A swipe is an out-and-back movement of the open palm made with the forearm. Older clips of users u03 to u06 were made by turning the wrist and were not recorded again. We use two methods to find a swipe. The fixed rules are the baseline. A cycle starts when the speed rises above 1.0 hand sizes per second. It ends when the hand has gone at least 0.5 hand sizes sideways, is back within 0.4 hand sizes of the start and within half of its largest excursion, and the speed is below 0.5. The direction of the first stroke gives the label. A cycle is rejected when the hand does not come back, when it lasts less than 0.25 s or more than 2 s, when the path is mostly vertical, or when the hand is lost for more than 2 frames. The cycle must not end at the turning point, where the hand stops for a moment. The second method is the segmentation of the dynamic classifier in Section 4.7.

[TBD: Otsu check of the speed threshold, task 3.6]

## 4.6 Static classification

Two classifiers name the five hand poses (experiment E1).

The learned classifier is a support vector machine with an RBF kernel on standardised features (L8). Its default features are 15 bend angles of the finger joints and 13 distances between points, which do not change when the hand is turned in the picture, plus the vertical direction of the thumb. The 63 normalised coordinates are kept for comparison, because a classifier trained on them in the pilot learned the tilt of the hand. The confidence is the largest class probability, from a sigmoid calibration on held-out clips. Stable frames of "no gesture" clips are used as a sixth class.

The rule-based classifier uses no learning. A finger other than the thumb is extended or bent according to the sum of its three bend angles. The thumb is extended according to the distance from the thumb tip to the base of the index finger. Thumb up and thumb down also need the thumb to point within about 60 degrees of vertical. For open palm and point the thumb does not matter. Each test is a smooth step, the score of a gesture is the product of its tests, and below a score of 0.5 the answer is "no gesture".

As a third, simpler method we use template matching (L7): one average hand per gesture, and the closest average wins. The ratio of the best to the second best distance (L8) shows when two gestures fit about equally well. We do not reject frames with this ratio.

The two main classifiers can also be required to agree; if they give different names, the answer is "no gesture". This check is optional; `evaluation/evaluate_agreement.py` measures it.

## 4.7 Dynamic classification

A frame counts as moving when the speed of the palm centre is above 0.5 hand sizes per second. A swipe stops for a moment at its turning point, so morphological closing (L11) of this one-dimensional binary signal fills pauses shorter than 0.5 s and keeps both strokes in one movement. Movements shorter than 0.25 s are ignored.

The palm path of a movement is moved to its starting point and divided by the hand size with one 3×3 homogeneous matrix (L12). It is then resampled to 16 points by linear interpolation, which gives 32 numbers that do not depend on the position or size of the hand or on the duration of the movement.

A support vector machine with an RBF kernel and balanced class weights assigns each path to swipe left, swipe right or "not a swipe". A swipe is accepted only if the hand has come back to where it started: within 0.4 hand sizes and within half of its largest excursion.

The classifier is trained on swipe clips, and on static and "no gesture" clips as examples of "not a swipe". Every training path is also used mirrored, so both directions have the same number of examples; test clips are never mirrored. The mirroring and the return condition were added after first results on the same clips had been seen.

The clips carry no start and end times. The true interval of a swipe is set automatically: from the first to the last frame in which the palm centre is more than 0.15 hand sizes away horizontally from its start. A swipe counts as found if the label is right and the intersection over union in time is above 0.5 (L8). Precision and recall are reported for each person, with that person left out of the training.

## 4.8 Calibration

Calibration is designed as a start-up step: the user holds each static gesture once and makes one swipe in each direction, and the program says which gesture to show. In our system it runs on recorded clips: clip 1 of every gesture of a user is the calibration, and the other clips of that user are used for testing (experiment E3). The guided version with the camera was cut.

From the held gestures it raises the stability thresholds if the user's hand is less steady than the defaults allow, adapts the finger thresholds of the rules by at most 30 percent and may lower the confidence threshold, but not below 0.5. From the swipes it sets the start and end speed and the minimum amplitude. Every value stays between 0.5 and 2 times its default. A step fails when the shown pose looks like a different gesture; a swipe step also fails when the first stroke goes the wrong way or the movement is too slow.

| Value | How it is set | Limit |
|---|---|---|
| Stability thresholds (palm speed, pose change) | 2 times the 99th percentile of the values while the gestures are held | Only raised, at most 2 times the default |
| Finger thresholds of the rules | Half from the steadiest second of each held gesture of the user, half from the default | At most 30 percent from the default |
| Confidence threshold | 10th percentile of the confidence on the frames the classifier gets right | Only lowered, not below 0.5 |
| Swipe start speed | 0.3 times the peak speed of the slower swipe, at least 2 times the stability speed | 0.5 to 2 times the default |
| Swipe end speed | Half of the start speed | 0.5 to 2 times the default |
| Smallest swipe | Half of the smaller first stroke | 0.5 to 2 times the default |

The learned classifier can be adapted as well: the calibration frames of the user are added to the training data of the static SVM. Experiment E3 compares the rules and the SVM with and without calibration. The swipe values change the fixed rules of Section 4.5, and the start speed also sets the speed above which a fast movement ends a hold (Section 4.9); the dynamic classifier of Section 4.7 does not use them. Without calibration every stage uses the default values, as the try-out tool does (Section 4.10).

## 4.9 False-trigger prevention

There is no activation gesture. A static gesture gives its command after 3 calm frames in a row with the same label and a confidence of at least 0.7. The open palm, which is also the hand shape of the swipes, waits 0.5 s in total. While the gesture is held, the command repeats every 0.2 s. Holding is easier than starting: a confidence of 0.5 is enough (the same idea as the double threshold in Canny), and 2 bad frames are tolerated, so fast movement ends a hold on the third bad frame in a row. A swipe ends any hold. For 1 s after a swipe no static gesture starts and no second swipe is accepted. Each safeguard can be switched off for experiment E4.

## 4.10 Live system

The stages above work frame by frame and use only past frames, except where Section 4.5 says otherwise. The demo commands are:

| Gesture | Command |
|---|---|
| Swipe left | Next slide |
| Swipe right | Previous slide |
| Thumb up | Volume up |
| Thumb down | Volume down |
| Fist | Leave the slide show |
| Point | Scroll down |
| Open palm | No command, display only |

A try-out tool (`tools/try_live.py`) runs the whole chain on a webcam. It trains the models from the recorded clips when it starts, asks the camera for 640 × 480 pictures and runs MediaPipe in video mode on every frame. A static pose is named only if the static SVM and the static rules agree, a swipe comes from the dynamic classifier of Section 4.7, and both go through the false-trigger prevention with its default values, without calibration. A swipe command comes about 0.5 s after the hand has stopped, because only then is it clear that a pause is the end of the movement and not its turning point. The preview window shows the mirrored picture with the 21 points, the current pose and its confidence, the frame rate and the last event.

By default no command is sent. With the option `--send` the tool presses the keys of the commands above: the arrow keys for the slides, the volume keys, Esc, and one step of the mouse wheel for scrolling. Thumb up, thumb down and point repeat while they are held; fist and the swipes act once. Moving the mouse into a screen corner stops the sending. No picture and no points are saved.

Limits. It is a test tool and not a finished demo: it does not show the three processing levels side by side and does not measure the time of each stage. In an informal test by one person, the fist, point and thumb poses were often triggered by accident; this was not counted. The frame rate and the delay from the hand to the command have not been measured yet (experiment E9).

[TBD: brightening of dark pictures, task 2.8]

## 4.11 Course methods in our system

Listing image processing methods and their properties is a learning outcome of the course (L1). The table below names each method, its lecture, where it is in our code, what it does for us and where it fails.

| Method | Lecture | Where in our code | What it does for us | Where it fails |
|---|---|---|---|---|
| Low, mid and high level | L1, slide 30 | `data_tools/record_landmarks.py` (picture to points); `runtime/frame_analyzer.py` (points to gesture) | Separates what MediaPipe does (picture to 21 points) from our own work (points to gesture) | We have no low-level step on pixels of our own yet. |
| Pretrained convolutional neural network | L9, slide 20 | `data_tools/record_landmarks.py`, MediaPipe Hand Landmarker | Gives 21 hand points per frame, without depending on skin colour | We cannot retrain it; its mistakes go into every later step. |
| Thresholding | L3, slide 9 | `stable_frames` in `data_tools/dataset_loader.py` (calm frames); `movements` in `recognition/dynamic_classifier.py` (moving frames) | Splits the frames into calm and moving by the speed of the palm | The thresholds were chosen by hand on the clips of one person. |
| Erosion | L11, slide 9 | `stable_frames` in `data_tools/dataset_loader.py` (`cv2.erode`), a window of 5 frames | Keeps only frames inside a calm stretch, so training frames are really still | It looks at later frames, so it works on recorded clips only, not live. |
| Closing | L11, slides 28 to 31 | `movements` in `recognition/dynamic_classifier.py` (`cv2.MORPH_CLOSE`) | Fills the short stop at the turning point, so both strokes of a swipe stay one movement | A pause longer than 0.5 s splits a swipe in two. |
| Median filter | L5, slide 17 | `_Motion` in `runtime/frame_analyzer.py`, over the last 10 frames | One wrong hand size does not disturb the speed | The size reacts late when the hand really comes closer or moves away. |
| First derivative | L5, slides 28 and 47 | `_Motion` in `runtime/frame_analyzer.py` | The speed of the palm in hand sizes per second | A derivative makes noise worse, so the points must be smoothed first. |
| Low-pass filter (1 euro filter) | L6, slides 23 to 27 | `OneEuroFilter` in `processing/smoothing.py` | Removes shaking; its cut-off rises when the hand moves fast, so the delay stays short | A calmer hand does not mean that more swipes are found. |
| Averaging and median filters, compared | L3, slide 24; L5, slide 17 | `FILTERS` in `evaluation/evaluate_smoothing.py` | Shows how our filter compares with the lecture filters (experiment E2) | Averages and the median count frames, so their delay in milliseconds depends on the frame rate of the clip (15 to 30 frames per second). |
| Fourier transform | L6, slides 12 and 13 | `spectrum` in `evaluation/evaluate_smoothing.py` (`np.fft.rfft`) | Shows that shaking is fast and a swipe is slow, in `docs/figures/fig_fourier.png` | Used only to explain the filters, not in the live system. |
| Double threshold (the same idea as in Canny) | L5, slide 63 | `CommandFilter` in `runtime/command_filter.py` (0.7 to start, 0.5 to hold) | A gesture is harder to start than to keep, so a flickering hold does not give two commands | The two values were set by hand, not learned. |
| Scaling and translation | L12, slides 8 and 22 | `normalize` in `processing/normalization.py` | The points no longer depend on where the hand is or how far it is from the camera | Rotation is kept on purpose, because thumb up and thumb down differ only by it. |
| Matrix composition in homogeneous coordinates | L12, slide 24 | `features` in `recognition/dynamic_classifier.py` | Moves the palm path to its start and scales it by the hand size in one 3×3 matrix | – |
| Mirroring | L12, slide 16 | `mirrored` in `recognition/dynamic_classifier.py` | Every training path is also used mirrored, so left and right swipes have the same number of examples | Added after the first results on the same clips; new recordings must confirm it. |
| Linear interpolation (the 1-D form of bilinear interpolation) | L12, slides 48 and 49 | `features` in `recognition/dynamic_classifier.py` | Squeezes every palm path into 16 points, whatever its length | Fine details of a long, slow movement are lost. |
| Feature descriptor | L8, slides 5 and 7 | `compute` in `processing/static_features.py` | 28 numbers that stay the same when the hand moves, grows or turns, plus the direction of the thumb | Unlike SIFT, we do not turn the hand upright, because then thumb up and thumb down look the same. |
| Support vector machine | L8, slide 29 | `make_model` in `recognition/static_classifier.py` (poses); `DynamicClassifier` in `recognition/dynamic_classifier.py` (swipes) | Learns the gestures from our own small dataset | It knows only the gestures it was trained on and calls almost any still hand one of them. |
| Template matching | L7, slide 38 | `TemplateMatcher` in `recognition/static_classifier.py` | One average hand per gesture; the closest average wins. A simple method to compare the SVM with | One average cannot hold a gesture that looks different from person to person. Numbers: `[TBD: official run of static_classifier.py, Section 5]`. |
| Ratio test | L8, slide 14 | `TemplateMatcher.predict_with_ratio` in `recognition/static_classifier.py` | Distance to the best template divided by distance to the second best; near 1 means two gestures fit about equally well | The test only shows that an answer is unsure. We use no ratio threshold to reject a frame. |
| False positives | L8, slide 11 | `FrameAnalyzer` with `agree_with` in `runtime/frame_analyzer.py` | The SVM and the rules must agree, otherwise the frame is "no gesture" | `tools/try_live.py` uses it live; preliminary measurement in Section 5. |
| Intersection over union | L8, slide 24 | `iou` and `score` in `recognition/dynamic_classifier.py` | A swipe counts as found only if its label is right and its time overlaps the true one by more than 0.5 | The true start and end are found automatically from the same points, not marked by hand. |
| Precision and recall | L8, slide 25 | `table` in `recognition/dynamic_classifier.py` (swipes); `print_confusion` in `recognition/static_classifier.py` (poses) | Counts found, missed and false swipes for each person, and gives recall and precision for every pose | – |

## 4.12 Implementation

The code is written in Python 3.13 with MediaPipe 1.5.0, OpenCV 5.1.0.95, NumPy 2.5.5, scikit-learn 1.10.0 and Matplotlib 3.11.2. The first clips were recorded with older versions. The folders follow the data flow: recording and loading, processing, recognition, runtime and evaluation, with automatic tests for the modules.

## Gaps

- [x] Write low, mid and high level next to the boxes of Figure 1 (in `report/sections/04_methodology.tex`).
- [x] Call 4.5 "temporal segmentation", not "image segmentation".
- [x] Add the table "Course methods in our system" (Murathan, task 4.4).
- [ ] Describe changes 1, 2, 3 and 5, and the others that were not cut. Missing: change 5 (brightening, not written) and 7 (Otsu, task 3.6).
- [x] Thumb rule: the code measures the distance from the thumb tip to the base of the index finger, not the bend of the thumb.
- [x] End of a hold: fast movement ends it on the third bad frame in a row, not at once.
- [x] The pause after a swipe also blocks a second swipe.
- [x] Open palm: it waits 0.5 seconds in total, not 0.5 seconds extra.
- [x] "All gestures are made with the right hand" may be wrong for u04 (task 4.2). The sentence was removed.
- [x] Say "the same idea as in Canny" and "as in SIFT". Do not say that we use them.
- [x] 4.10: describe the live system. `runtime/live_demo.py` does not exist, so `tools/try_live.py` is described.
- [ ] Compile the LaTeX report on Overleaf and check Figure 1 and the method table.
