CENG 391
Introduction to Image
Understanding:
Feature Descriptors and
Object Detection

Corner Detection - Recap
We have seen Harris and
SIFT1 interest point
detectors and especially
we talked about scale
invariancy in SIFT.
To match interest points
(regions), using SSD
(sum of squared
match?
differences)
is not adequate.
1 D.Lowe, “Distinctive Image Features from Scale-Invariant Keypoints”, IJCV 2004. 2

Feature Matching
How do we find point correspondences
automatically?
3

Feature Matching
Let’s use descriptors to describe interest points!
Are these vectors
d
| d   |                        | d' d' |
| --- | ---------------------- | ----- |
| 1 2 | similar to each other? | 1     |
2
4

Descriptors
What can we put into a descriptor vector?
• Location of each detected corner
(x,y)
• Orientation of the corner
(in Harris, eigenvector can be used)
• Scale of the corner
(the image scale which gives the
maximum response at this location)
(SIFT has this)
We need to do better than that.
d d
Let’s describe the patch around the corner. 1 2
5

SIFT Descriptor
Step 1: Dominant Orientation Estimation
• Take 16x16 square window around detected feature
• Compute gradient orientation for each pixel
• Throw out weak edges (threshold gradient magnitude)
• Create histogram of surviving edge orientations
0 2π
angle histogram
Dominant
Actually 16x16,
orientation (θ)
showing here 8x8
6
Adapted from slide by David Lowe

SIFT Descriptor
Step 2: Descriptor
• Rotate and scale window according to dominant orientation θ and scale σ.
• Divide the 16x16 window into a 4x4 grid of cells (2x2 case shown below)
• Compute an orientation histogram for each cell
• 16 cells * 8 orientations = 128 dimensional descriptor
7
Adapted from slide by David Lowe

SIFT Descriptor
8

Feature matching
| Given a feature in I |                                                      | , how to find the best match in I |               |            | ?   |
| -------------------- | ---------------------------------------------------- | --------------------------------- | ------------- | ---------- | --- |
|                      |                                                      | 1                                 |               |            | 2   |
| 1.                   | Define distance function that compares two features  |                                   |               |            |     |
|                      | - Simplest approach is SSD(f                         |                                   | , f ) where f | , f  are   |     |
|                      |                                                      |                                   | 1 2           | 1 2        |     |
square window of pixels around feature point.
- If you have a feature descriptor (e.g. SIFT), then a
function measuring the distance between the two
descriptor vectors is defined. E.g. Euclidean distance.
| 2.  | Test all the features in I | , find the one with min  |     |     |     |
| --- | -------------------------- | ------------------------ | --- | --- | --- |
2
distance
9
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

Feature distance
50
75
200
feature distance
(we expect this distance
large for false matches)
10
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

True/false positives
50
true match
75
200
false match
feature distance
The distance threshold affects performance
– True positives = # of detected matches that are correct
– False positives = # of detected matches that are incorrect
11
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

Matching features
What do we do about the “bad” matches?
12
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

Feature distance ratio
Simple distance value can not differentiate between very
ambiguous (bad) matches
f
? ? ?
1
I I
1 2
13
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

Feature distance ratio
Better approach: ratio = Distance(f , f ) / Distance(f , f ')
1 2 1 2
• f is the best match to f in I
2 1 2
• f ' is the 2nd best match to f in I
2 1 2
• Ratio gives small values for ambiguous matches
f f ' f
1 2 2
I I
1 2
14
Slide source CSE 576 Lecture Notes (Univ. of Washington, S.Seitz, R.Szeliski)

Elimination with geometric constraints
A very simple model will be estimating a translation vector and
eliminate matches that translate very differently.
15

Elimination with geometric constraints
Same translation does not occur for all points in a 3D (even in a
2D) scene! But still it helps to eliminate very irrelevant movements.
Incorrect
matches that
will hopefully
be eliminated.
16

HOG
(Histogram of oriented gradients)
Given a pixel location (i,j)
in an image and a block
around it,
we want to compute
HOG feature.
HOG employs a sliding
window approach to detect
objects of varying sizes.
17

HOG
(Histogram of oriented gradients)
Step 1: Divide block into a square grid of sub blocks
(called “cells”)
(2x2 grid in our example, resulting in four cells).
18

HOG
(Histogram of oriented gradients)
Step 2: Compute orientation histogram of each cell.
Step 3: Concatenate the four histograms of each block.
Step 4: Normalize the resultant vector (E.g. by L1 norm).
19

HOG Results
20

Object Detection with HOG
Outline:
• What is Object Detection?
• Sliding Window Technique
• Gradient-based Features (HOG)
• Machine Learning
• Non-Maxima Suppression (NMS)
21

Object Detection
Multiple outputs:
- Bounding box
- Label
(object recognition)
- Score
22

Object Detection
Detection Competitions:
VOC: 20 classes
- Pascal VOC
- COCO
- ImageNet ILSVRC
ImageNet: 200 classes, 518k images
COCO: 200 classes
23

Object Detection
Valid detection is based on Intersection over Union score:
Detection is considered as True-Positive if IoU score is
higher than 0.5.
24

Object Detection
Algorithms are compared with
Precision-Recall curves:
Precision =
Recall =
Average Precision (AP): Area under curve
mean Average Precision (mAP) is simply all the AP values
averaged over different classes.
25

Object Detection
26

Sliding Window Technique
A window/block is moved and enlarged systematically.
Window-wise decisions are made.
extract
features
An example for face detection:
Figure source
27

Object Detection with HOG
We can describe the windows with histograms of gradients
(E.g. HOG).
• invariance to small shifts and rotations
• offers more spatial information compared to a single global
histogram
How do we learn which windows are similar to each other?
28

Learning Classifiers
We use machine learning to discriminate descriptors (HOG)
E.g: SVM, Logistic Regression etc.
29

Non-Maxima Suppression (NMS)
When detections overlap for the same object class, the
ones with lower scores are eliminated.
30