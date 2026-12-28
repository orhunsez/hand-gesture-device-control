# 1 Introduction

> Draft of Dec 28, 2026 (Murathan, task 4.4), due Dec 28, 2026

## 1.1 Motivation

Sometimes a person cannot or should not touch a computer. A presenter wants to change slides while standing away from the laptop. A cook or a lab worker has dirty hands or wears gloves. A doctor in an operating room must keep their hands sterile. Hand gestures are a natural way to give commands in these cases, because people already use them to communicate, and they need only an ordinary webcam instead of special hardware. Gesture interfaces have therefore been proposed for home automation, video conferencing and cars (Kapitanov et al., 2024).

## 1.2 Problem statement

To control a device with gestures, a system must decide from camera pictures alone whether a hand is present, which gesture it shows, and when a gesture starts and ends. This is hard for three reasons. First, the look of the hand changes with the light, the background and the distance to the camera. Second, hands differ in size and shape, and every person makes the same gesture a little differently. Third, and most important, the hand also moves when the user does not want to give a command, for example while resting or reaching for the keyboard. Every such movement that the system takes for a gesture causes an unwanted action. Jacob (1990) called this the "Midas touch" problem.

## 1.3 Aim and objectives

Our aim is a gesture interface for a single ordinary webcam that recognises five hand poses (fist, open palm, thumb up, thumb down, point) and two swipes (left and right), and that ignores hand movements that are not meant as commands. We split this aim into six questions. Each question is answered by one or more of the experiments E1 to E9 in Section 5.

1. How well are the five poses recognised for a new person, and which classifier is best? (E1, E5)
2. How much shaking does our filter remove, and how much delay does it add? (E2)
3. How many swipes of a new person are found, and how many false ones appear? (E5)
4. Do calibration and the safety checks reduce false commands? (E3, E4)
5. How much worse does the system get with a cluttered background, dim light or a far hand? (E6, E7, E8)
6. Is the system fast enough to use live? (E9)

## 1.4 Our approach

Each camera picture is first reduced to 21 hand points by MediaPipe Hands, a pretrained model (Zhang et al., 2020). Everything after that is our own work. The points are smoothed over time with a 1 euro filter (Casiez et al., 2012) and normalised for position and hand size. A static branch names hand poses that are held still and compares an SVM with a rule-based baseline. A dynamic branch finds swipes as out-and-back movements of the palm centre. Calibration for each person and several checks against false commands complete the chain.

The course describes image understanding as three levels (L1, slide 30). In our system the camera picture is the low level, the 21 points are the mid level, and the gesture with its command is the high level. The main idea of our work is this: the lectures clean up a row of pixels, and we clean up a row of video frames. The same tools work on both. For example, erosion removes thin white lines in a picture (L11, slide 9); in our clips, it removes the moments when the hand was still for only a blink. Section 4 lists every course method we use and where it is in our code.

## 1.5 Contributions

- A recognition chain on top of MediaPipe's 21 points: smoothing, normalisation, a static branch with an SVM and rules, a dynamic branch for swipes, calibration and checks against false commands.
- Our own dataset of labelled hand-point clips from several people, recorded in four blocks that change one condition at a time: background, light and distance. Only the points are stored, never the pictures.
- An evaluation in which the person being tested is never in the training data, and in which each condition is compared within the same people.
- A table that connects each step of the system to the course method behind it and to the place in our code where it is used.

## 1.6 Structure of the report

Section 2 describes related work on finding hands, gesture datasets, gesture recognition, false triggers and smoothing. Section 3 describes the gesture set, our recordings and how we split the data. Section 4 explains each step of the method and the course methods behind it. Section 5 reports the experiments E1 to E9. Section 6 discusses what the results mean and where the system fails. Section 7 concludes and names future work. Section 8 lists who did what, Section 9 declares the use of AI tools, and the appendix holds the run log.

## Gaps

- [x] Write 1.3 with the six questions.
- [x] Turn 1.5 into three or four points.
- [x] Add the main idea of the course plan: the lectures clean up a row of pixels; we clean up a row of video frames.
- [x] Add one sentence for each remaining section.
