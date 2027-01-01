# Course plan: where our project is going and how it fits CENG 391

*Written on 26 December 2026. This is a plan. No code has been changed yet.*
*Final report: Monday 4 January. Presentations: Friday 8 and Friday 15 January.*

Everyone reads sections 1 to 3. After that, read the parts with your name on them.
"L5, slide 17" means lecture 5, slide 17.

## 1. The short version

Our project stays the same:

```
camera picture  →  21 hand points  →  gesture  →  command
  LOW level          MID level        HIGH level
```

The problem: our code already uses many methods from the lectures, but our report hardly
ever names them. "Histogram", "Otsu", "erosion" and "precision" do not appear in it once.

We fix that in three steps:

1. **Say it.** Name the lecture method behind the steps we already have.
2. **Finish it.** Build the missing parts with lecture methods: swipe classifier, live demo,
   recordings, experiments.
3. **Add a little.** Put in a few small lecture methods where they help.

One rule: **we only claim what the code really does.** The lecturer can ask any of us to show it.

### The idea to remember

> The lectures clean up a row of **pixels**. We clean up a row of **video frames**.
> The same tools work on both.

Example: in a photo, *erosion* removes thin white lines. In our clips, erosion removes the
moments when the hand was still for only a blink.

This is our answer to "where is the image processing?", and it is the story of our
presentation.

## 2. Who does what, and when

The names follow the task table in our report. They are suggestions, so swap if you like.

| Who | Main job | Also |
|---|---|---|
| Berzan | Recordings (section 6) | Changes 7 and 8 |
| Abidin | Swipe classifier (change 3) | Changes 6 and 9 |
| Orhun | Live demo (change 4) | Changes 1, 2 and 5 |
| Murathan | Report (section 7) | Change 10 |
| Everyone | Get recorded, read the report, practise the answers in section 8 | |

| When | Goal |
|---|---|
| Sat 26 – Sun 27 Dec | Answer the three open questions in section 6. Do changes 1 and 2. Start recording. |
| Mon 28 – Wed 30 Dec | Finish recording. Finish the other changes. After Wednesday: no new features. |
| Thu 31 Dec – Sat 2 Jan | Run experiments E1 to E9 on the new clips. Fill in the tables. Write Discussion and Conclusion. |
| Sun 3 Jan | Everyone reads the whole report and checks it against the code. |
| **Mon 4 Jan** | **Hand in the report.** |
| Tue 5 – Thu 7 Jan | Make the slides, practise the demo, film a backup video of it. |
| **Fri 8 or 15 Jan** | **Present.** |

If time runs out, drop changes in this order: 10, 9, 7, 6, 5. Never drop the recordings,
changes 1 to 4, the Discussion or the Conclusion.

## 3. The course checklist

These are the topics from the course outline (L1, slide 7).

| Course topic | Already in our code | What we add |
|---|---|---|
| Image enhancement, histograms | Nothing yet | Brighten dark camera pictures (change 5) |
| Spatial and frequency filtering | Low-pass filter, median filter, derivative | Compare our filter with the lecture's filters (change 6) |
| Lines, edges, corners | The double-threshold idea from Canny | Nothing. We don't force it |
| Feature description | A descriptor for every frame | Template matching with the ratio test (change 10) |
| Object detection, with and without deep learning | MediaPipe (a CNN) and our SVM | Swipe classifier, box + label + score, precision and recall (changes 3, 4, 8) |
| Image segmentation | Thresholds, on the hand's speed | Otsu picks the threshold (change 7) |
| Morphology | Erosion | Use its real name in the code (change 8) |
| Image warping | Move, scale, rotate, mirror | One matrix, a mirror step, a straightened hand picture (changes 4 and 9) |
| Camera geometry | Nothing | Nothing. We leave it out |

## 4. Say it: what we already do

These sentences are true today and can go straight into the report.

| Sentence | Lecture | Proof in the code |
|---|---|---|
| MediaPipe turns the picture into points (mid level). Our classifiers turn the points into meaning (high level). | L1, slide 30 | `runtime/frame_analyzer.py:96-104` |
| The 1 euro filter is a low-pass filter along time. Its cut-off rises when the hand moves fast. | L6, slides 23–27 | `processing/smoothing.py:76-77` |
| A median filter over 10 frames stops one wrong hand size from disturbing the speed. | L5, slide 17 | `runtime/frame_analyzer.py:65-67` |
| Speed is a first derivative. Derivatives make noise worse, so we smooth first. | L5, slides 28 and 47 | `runtime/frame_analyzer.py:72`, `:109` |
| Training frames are chosen with a threshold and then an erosion over 5 frames. | L3, slide 9; L11, slide 9 | `data_tools/dataset_loader.py:124-126` |
| Confidence 0.7 starts a gesture and 0.5 keeps it. This is the double-threshold idea from Canny. | L5, slide 63 | `runtime/command_filter.py:115`, `:130` |
| Normalisation is a combination of scaling and translation. | L12, slides 8, 22, 24 | `processing/normalization.py:41`, `:59-60` |
| Each frame becomes a descriptor: 28 numbers that stay the same when the hand moves, gets bigger or turns in the picture, plus the direction of the thumb. | L8, slides 5 and 7 | `processing/static_features.py:105-115` |
| MediaPipe is a pretrained CNN. Our own SVM works on features we designed by hand. | L9, slide 20; L8, slide 29 | `data_tools/record_landmarks.py:224-229`, `recognition/static_classifier.py:36-38` |

## 5. The changes

How we tested: train on everyone else, then test on a person the program has never seen.
That gives 138 clips of still gestures from six people, and 45 swipe clips from seven.

### Must have

**1. Fix one rule** *(Orhun)*

- Our rules want the thumb spread out for an open palm. Four people keep the thumb close to
  the hand, so the rules miss their open palms.
- In `recognition/static_rules.py:52`, change the first `1` to `None` ("the thumb does
  not matter").
- Result: 118 → **138** of 138 clips right.

**2. Safety check: two classifiers must agree** *(Orhun, after change 1)*

- Our SVM knows only five gestures, so it calls almost *any* still hand one of the five. We
  showed it gestures it had never learned. It would have fired a command in 128 of 136 clips.
  (Two of the 138 clips have too few still frames for this test.)
- If the SVM **and** the rules must give the same answer, that drops to **2** of 136. All 136
  known gestures still work.
- About 3 lines at `runtime/frame_analyzer.py:103`.
- Lecture words: false positives and precision (L8, slides 11 and 25).

**3. The swipe classifier** *(Abidin)*

- Still missing. Today, fixed rules find 23 of 45 swipes.
- New idea: each time the hand moves, take its path, squeeze it into 16 points, and let an SVM
  say "left", "right" or "not a swipe".
- Result: **32** of 45, and no swipe in any of the 192 still clips.
- New file `recognition/dynamic_classifier.py`, about 80 lines.
- Lecture words: linear interpolation (the 1-D version of L12, slides 48–49), SVM (L8, slide
  29), IoU (L8, slide 24). A swipe counts as found only if the label is right and its time
  matches: IoU above 0.5.
- Done when it prints found, missed, false, precision and recall for each person.

**4. The live demo** *(Orhun)*

- Still missing. The other parts exist and only need to be connected to the camera, in a new
  file `runtime/live_demo.py`. Start with today's swipe finder and put in change 3 when it is
  ready.
- The window shows the three levels from L1, slide 30:
  - **Low:** the camera picture and its brightness.
  - **Mid:** the 21 points, a box around the hand, and a straightened picture of the hand
    (`cv2.warpAffine`; L12, slides 40–49).
  - **High:** gesture name, score and last command.
- Box + label + score is exactly how L8, slide 22 describes object detection.
- Done when it survives two minutes of normal hand movement without a false command.

### Small course steps

**5. Brighten dark pictures** *(Orhun)*

- This will be our main step on real pixels, so it matters a lot for this course.
- For each camera picture: make a histogram and take the average brightness. If it is too
  dark, use gamma correction before MediaPipe sees it. Bright pictures stay as they are.
- New file `processing/frame_quality.py`, about 25 lines. It takes about 4 ms per picture.
- Lecture: histogram (L4, slide 2), gamma (L3, slides 15–23).
- **Careful:** we tried it only on *drawn* dark hands so far (MediaPipe found 215 of 288
  instead of 170). It has to prove itself on real hands in experiment E7. Do not change the
  recorder, or old and new clips can no longer be compared.

**6. Compare our filter with the lecture's filters** *(Abidin)*

- Removing shaking normally costs time. Ours removes the most and has the shortest delay:

| Filter | Shaking removed | Delay |
|---|---|---|
| Average of 3 frames | 62% | 48 ms |
| Average of 5 frames | 77% | 96 ms |
| Median of 5 frames | 65% | 96 ms |
| Low-pass, 1 Hz | 81% | 134 ms |
| Low-pass, 4 Hz | 52% | 38 ms |
| **1 euro (ours)** | **84%** | **34 ms** |

- Add a Fourier picture: shaking is fast (high frequency), a swipe is slow. Only 1% of a
  swipe's energy is above 2 Hz. For a still hand it is 36%, and 7% after our filter.
- About 45 lines in `evaluation/evaluate_smoothing.py`.
- Lecture: averaging (L3, slide 24), median (L5, slide 17), low-pass (L6, slides 23–35).
- **Be honest:** the filter makes the hand calmer. It does not make us find more swipes.

**7. Let Otsu pick the threshold** *(Berzan)*

- A swipe starts when the hand is faster than 1.0 hand sizes per second. We picked 1.0 by hand.
- Otsu's method looks at the histogram of all speeds and finds the best cut by itself: 0.78.
  Both values find 23 of 45 swipes and no false ones, so a lecture method backs up our choice.
- New file `evaluation/evaluate_thresholds.py`, about 70 lines.
- Lecture: Otsu (L10, slides 13–16), log transform (L3, slides 12–14).
- **Careful:** this works on the logarithm of the speed. On the plain speed, Otsu says 1.75
  and finds only 21.

**8. Use the lecture's names in the code** *(Berzan)*

- `data_tools/dataset_loader.py:121-122`: use `cv2.erode`. Same result on all 237 clips, about
  3 lines (L11, slide 9).
- `recognition/static_classifier.py`, `print_confusion`: print precision next to recall. About 2
  lines (L8, slide 25).

**9. One matrix and a mirror step** *(Abidin)*

- Our normalisation is two scalings and one shift, so it fits into one 3×3 matrix. Same result
  on all 12,200 frames. About 8 lines in `processing/normalization.py`, plus a test
  (L12, slides 8, 22 and 24).
- The mirror step flips a hand when it is the "wrong way round", so all hands look alike. About
  4 lines in `processing/static_features.py` (L12, slide 16). For the SVM on the plain 63 numbers
  this gives 122 → **138** of 138.

**10. More classifiers to compare** *(Murathan)*

- Comparing methods is a goal of the course (L1, slide 8). Add these to
  `recognition/static_classifier.py`:
- **Template matching:** keep one average hand per gesture and pick the closest one (L7, slide
  38). About 8 lines, 136 of 138. The ratio test (L8, slide 14) shows when it is unsure: a ratio
  near 1 means two gestures fit equally well.
- **Optional, a small neural network** with ReLU and softmax (L9, slides 12 and 15). About 4
  lines, 138 of 138, the same as our SVM.

### Tried and rejected

Put these in the report too. They show that we compared things and did not guess.

- **Turning every hand upright**, like SIFT does (L8, slide 7): only 126 of 138. Thumb up and
  thumb down then look the same.
- **Sliding window with non-maxima suppression** for swipes (L8, slides 27 and 30): finds 37 of
  45, but with 5 false swipes instead of 1.

## 6. Recordings: our biggest risk

Our report promises to test background, light and distance. Today's clips cannot do that. We
have **no** "no gesture" clips, and dim light was only ever recorded together with far distance.

### First, three open questions

1. **What background did u03 to u06 have?** The report says plain. The files of all 121 clips
   say cluttered.
2. **Did u04 use the left hand?** In all 25 still clips the hand is mirrored.
3. **What does our demo control?** Not decided yet. Suggestion: presentation slides, with
   swipes for next and previous.

### Then record

Each person records four blocks. Only **one** thing changes each time:

| Block | Background | Light | Distance |
|---|---|---|---|
| A | plain | bright | near |
| B | **cluttered** | bright | near |
| C | plain | **dim** | near |
| D | plain | bright | **far** |

In each block: 4 clips of every still gesture, 4 of each swipe and 8 "no gesture" clips. That is
144 clips per person, with at least 9.5 minutes of pure recording.

**Short on time? Record fewer clips per gesture, but always all four blocks.**

- Use the **right hand**.
- **Swipe** with the whole forearm, at least one hand size to the side, and come back. No wrist
  flick.
- **"No gesture"** means normal life: scratch your head, reach for the keyboard, wave, rest your
  hand.

Record (change the words to fit):

```
.venv\Scripts\python.exe data_tools/record_landmarks.py --user u03 --gesture fist --background plain --lighting bright --distance near
```

Check after every session:

```
.venv\Scripts\python.exe data_tools/validate_dataset.py
```

For the dark-picture test (change 5), also record some clips of **your own** hand with
`--save-video` and a separate user id. Never commit the videos, because faces are visible.

## 7. The report

### The experiments, in simple words

| Experiment | Question | What it needs |
|---|---|---|
| E1 | Which classifier is best? | Changes 1, 8, 9 and 10 |
| E2 | Which filter is best? | Change 6 |
| E3 | Does calibrating for each person help? | New clips |
| E4 | Do our checks stop false commands? | Change 2 and "no gesture" clips |
| E5 | Does it work for new people? | Block A of everyone |
| E6, E7, E8 | Does it survive a messy background, dim light, a far hand? | Blocks B, C, D against A; change 5 for E7 |
| E9 | How fast is it? | The live demo, with a timer around MediaPipe on an idle computer |

### Add

- **A table "Course methods in our system":** the method, where we use it, what it is good at,
  where it fails. Listing methods and their properties is a course goal (L1, slide 8). Sections
  3 and 4 of this plan are a first draft.
- **Section 4.1:** write low, mid and high level next to the boxes in Figure 1.
- **Section 4.5:** call it "temporal segmentation" (finding the start and end of a swipe).
- **Section 5:** precision, recall and a confusion matrix.
- **Discussion, and Conclusion with Future Work:** both are required and still missing.
- **AI declaration:** required. This plan was written with an AI assistant (Claude Code), which
  also ran the checks. List it.

### Correct

1. **5.2, the low score of u04.** The report blames the tilt of the hand. That is not the
   reason: turning the hands back left the score at 10 of 25 clips, mirroring them gave 25 of 25.
   If u04 used the left hand, "all gestures are made with the right hand" in 4.2 is wrong too.
2. **3.3, 5.2 and 8.1, the background of u03 to u06.** See open question 1.
3. **4.6, the thumb rule.** The code measures the distance from the thumb tip to the base of the
   index finger, not how much the thumb bends.
4. **4.6, the end of a hold.** Fast movement ends it on the third bad frame in a row, not at
   once. The pause after a swipe also blocks a second swipe.
5. **4.5, the open palm** waits 0.5 s in total, not 0.5 s extra.
6. **5.1, the smoothing numbers.** 84 and 68 percent are from an older run. For the pilot person
   the script now gives 83 and 64 percent.

### Say it right

| Don't say | Say |
|---|---|
| "Image segmentation" for finding swipes | "Temporal segmentation" |
| "We use Canny" or "we use SIFT" | "The same idea as in Canny" or "as in SIFT" |
| "Our CNN" | "MediaPipe's pretrained CNN" |
| "100% accurate" | "138 of 138 clips from six people" |
| "Real-time" | Nothing, until E9 has measured it |

## 8. Questions the lecturer may ask

Each of us should be able to answer all six.

1. **Where is the image processing?** We brighten dark camera pictures (only say this once change
   5 is in). MediaPipe then finds 21 points, and we use the lecture's tools on them along time:
   low-pass filter, threshold, erosion and 2D transformations.
2. **MediaPipe finds the hand. What did you do?** It gives us 21 points, not a gesture. We
   recorded the data and built the filtering, the features, the classifiers, the swipe finder,
   the calibration and the checks against false commands.
3. **Why not deep learning for everything?** We have about 240 clips. That is enough for an SVM
   on 29 hand-made numbers, but not for training our own CNN.
4. **Why this filter?** With about the same delay, a normal low-pass filter removes 52% of the
   shaking. Ours removes 84%.
5. **Does it work for new people?** We always test on a person who was not in the training data.
   Then give the number from the new recordings, and say that it is a small group.
6. **Why did it miss swipes?** Four people only turned the wrist, so the palm hardly moved. A
   swipe is now defined as an arm movement, and those swipes get recorded again.

## 9. How sure are we?

- All numbers come from quick checks on our own clips on 26 December. The code of those checks is
  not saved in the project, so the final numbers must come from the scripts we write now.
- "138 of 138" does not mean perfect. It is six people, and clips of the same gesture look almost
  the same.
- We found changes 1, 2 and 9 by looking at these same clips. Only new recordings can confirm them.
- 9 of our 10 test files pass. `tests/test_calibration.py` stops with a FAIL on the libraries
  installed now. The likely cause is the scikit-learn version (1.9.1 here, 1.7.2 in the report).
  Write exact versions into `requirements.txt`, so everyone gets the same numbers.
