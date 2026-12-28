# 2 Related work

> Draft of Dec 28, 2026 (Murathan, task 4.4), due Dec 28, 2026

## 2.1 Finding the hand

Classical systems find the hand by its skin colour and then study the outline of the largest skin region. Rahmat et al. (2019), for example, find skin pixels by combining the HSV and YCbCr colour spaces, remove the background with an averaging method, and count fingers from the outline of the hand to control a slide show or a music player. Keeping the pixels whose colour lies in a chosen range is a form of thresholding (L3, slide 9; L10, slide 5). They report up to 96.87% correct results in good light, but in dim light the skin is often not found at all. Our own first prototype followed this approach and had the same problem.

MediaPipe Hands (Zhang et al., 2020) instead uses two learned models: a palm detector that finds the hand, and a landmark model that returns 21 hand points inside the found region. Both are convolutional neural networks (L9, slide 20). We use the Hand Landmarker model in Google's MediaPipe, as described in its guide (Google, Hand Landmarker guide). All our later steps work on the shape of the hand and not on its colour.

## 2.2 Gesture datasets

Large public datasets exist for hand gestures. HaGRID (Kapitanov et al., 2024) holds 554,800 pictures of 18 static gestures chosen for device control, recorded by 37,583 people at distances of 0.5 to 4 metres. Jester (Materzynska et al., 2019) is a large video dataset of dynamic hand gestures. Neither matches our gesture set, and neither is organised by the background, light and distance conditions that we want to compare. We therefore record our own data, store only the hand points, and label every clip with its user and its recording conditions.

## 2.3 Static and dynamic gestures

Video-based methods name gestures directly from a row of pictures. Molchanov et al. (2016) use a recurrent 3D convolutional network to find and name dynamic gestures in running video. Such models are accurate, but they need much training data and much computation. Methods based on hand points work on the 21 points instead, so their input is much smaller. Schlüsener and Bücker (2022) name dynamic gestures from hand points taken from the Jester videos, with few-shot learning models that have an LSTM at their core; recurrent networks are not part of our course. We follow the hand-point line of work: static gestures are named from the points of one frame and swipes from a short path of the palm. For both we use an SVM on numbers we designed ourselves (L8, slide 29), and for the static gestures we compare it with simple rules.

## 2.4 Continuous recognition and false triggers

In a live system, gestures appear inside a running stream of hand movement, so the system must also decide where a gesture starts and where it ends. This is called gesture spotting. Molchanov et al. (2016) handle it by finding gestures while the video is still running. A related problem was described by Jacob (1990) for eye-tracking interfaces as the "Midas touch" problem: if every movement counts as a command, the user starts actions they did not want. In the words of the course, these are false positives (L8, slide 11). To limit them, our system uses a "no gesture" class, a hold time for static gestures, separate start and end thresholds, and a pause after each swipe.

## 2.5 Smoothing

Hand points found frame by frame shake a little, even when the hand is still. A moving average removes this shaking (L3, slide 24) but adds delay, so fast movements such as swipes look late and weak. The 1 euro filter (Casiez et al., 2012) solves this by changing its cut-off frequency with the speed of the signal: it smooths strongly when the hand is slow and lightly when it moves fast. It is a low-pass filter along time (L6, slides 23 to 27). It is simple and uses only past frames, so we use it to smooth every coordinate of every point.

## 2.6 Comparison

| Source | Input | Gestures | Data | How we differ |
|---|---|---|---|---|
| Rahmat et al. (2019) | Colour pictures; skin colour in HSV and YCbCr | Number of raised fingers, to control applications | Up to 96.87% correct in good light | We use hand points, not colour, because colour fails in dim light. |
| Zhang et al. (2020) | Colour pictures | None; it returns 21 hand points | – | We use it as a pretrained first step. The gestures are our own work. |
| Kapitanov et al. (2024), HaGRID | Pictures | 18 static gestures for device control | 554,800 pictures from 37,583 people | Other gestures and no conditions to compare; we store only hand points. |
| Materzynska et al. (2019), Jester | Video | Dynamic hand gestures | A large video dataset | Not organised by background, light and distance. |
| Molchanov et al. (2016) | Video, recurrent 3D CNN | Dynamic gestures, found in running video | Needs much training data | We work on hand points with an SVM, which we can train on our small dataset. |
| Schlüsener and Bücker (2022) | Hand points from the Jester videos | Dynamic gestures, few-shot learning with an LSTM | Jester | Closest to our work. We use an SVM on numbers we designed, and rules as a baseline. |
| Jacob (1990) | Eye movements | – | – | We take the "Midas touch" problem to hand gestures and measure false commands. |
| Casiez et al. (2012) | Any noisy signal | – | – | We use their filter on every hand point and compare it with the lecture filters. |

## Gaps

- [x] Add a table: source, input, gestures, data, how we differ.
- [x] Name the lecture behind each method where there is one.
- [x] Open the papers of Materzynska et al. and Molchanov et al. by hand. Done in task 4.3 (Dec 27, 2026).
