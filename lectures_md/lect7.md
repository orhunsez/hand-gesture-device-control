CENG 391
Introduction to Image
Understanding:
Line and Corner Detection

Edge Detection (reminder)
Previously we have seen spatial filtering
and some filters specialized to detect edges:
| -1 -2 | -1  | -1 0 | 1   |
| ----- | --- | ---- | --- |
| 0 0   | 0   | -2 0 | 2   |
| 1 2   | 1   | -1 0 | 1   |
Sobel filters
2

Line Detection (with spatial filters)
We can also come up with filters to detect lines.
The masks below will extract lines that are one
pixel thick and running in a particular direction.
3

Line Detection (with spatial filters)
4
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
A binary image
(lines with varying
thickness and orientations)
After processing with -45°line detector
Since the filter is designed for a certain
thickness, thicker lines were not detected.

Line Detection with Hough Transform
It is a global approach to extract dominant lines.
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
I.e. it does not find the individual pixels of a line.
| Consider a point (x |     | ,y ) in xy-plane.  |     |     |     |     |
| ------------------- | --- | ------------------ | --- | --- | --- | --- |
i i
| Infinite many lines pass through (x |     |     |     | ,y ), and all of them  |     |     |
| ----------------------------------- | --- | --- | --- | ---------------------- | --- | --- |
i i
| satisfy b=-x | a+y |   (same as y |  = ax | +b) for varying  |     |     |
| ------------ | --- | ------------ | ----- | ---------------- | --- | --- |
|              | i   | i            | i     | i                |     |     |
values of a and b.
In parameter space,
(ab-plane), lines
passing through
(x ,y ) forms a line.
i i
|     |     |     | xy-plane |     | parameter space | 5   |
| --- | --- | --- | -------- | --- | --------------- | --- |

Line Detection with Hough Transform
6
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
Now, consider another point (x ,y ) and lines passing
j j
through it (another line in ab-plane).
Intersection in ab-plane
gives the line through
(x ,y ) and (x ,y ).
i i j j
Representing the lines with slope equations causes
some problems. E.g. slope approaches infinity for
vertical lines.

Line Detection with Hough Transform
7
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
A solution is using (ρ,θ) representation of a line:
x cos θ + y sin θ = ρ
Similarly, intersections in ρθ-plane indicate lines.
The more curves insect at a point in parameter space
the more points exist on that line in xy-plane.
xy-plane parameter space accumulator cells

Hough Transform: Toy Example
8
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
Image of size 101x101
pixels containing 5 points
Corresponding
parameter space.
(A and B are the lines
containing 3 points,
i.e. they are diagonals)

Hough Transform: Procedure
9
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
Standard approach:
- Obtain a binary image using any method (e.g.
Canny edge detector)
- Specify subdivisions (cell size) in ρθ -plane
- Check counts in accumulator cells to get high
pixels concentrations
- Convert the maximum pixels concentration points
xy
to lines in -plane

Hough Transform: Example
10
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
From top-left: Airport aerial image, Canny edge detection result,
Hough parameter space, lines in image plane corresponding the
maxima in parameter space, lines superimposed on the original image

Hough Transform: Class Exercise
11
)2002(
gnissecorP
egamI
latigiD
,sdooW
&
zelaznoG
morf
nekat
segamI
In the image below, what is the maximum value
for the accumulator cell in (ρ,θ) space?
And what are the corresponding ρ and θ ?
ρ
= 5, θ = 90°
max = 8

Interest Point Detection: Motivation
Image matching: We need to match certain
points in two images of the same object.
12

Interest Point Detection: Motivation
Let’s say that I want to stitch these two images:
13

Interest Point Detection: Motivation
I need to find point pairs in these images and
compute a transformation matrix to align images.
We are after repeatable and distinctive points.
They are called interest points or feature points.
14

Corner Detection: Basic Idea
Which small windows can make a good interest point?
Pick small regions you can match between these two images.
15

Corner Detection: Basic Idea
Which small windows can make a good interest point?
Shifting a window in any direction should give a large
change in intensity.
16

Corner Detection
Most of the gradient-based corner detectors use autocorrelation matrix C:
2
|     |     | é   | I   | I I | ù   |     |
| --- | --- | --- | --- | --- | --- | --- |
w(x,y): weighting function
|     | å    |     | x   | x   | y   |     |
| --- | ---- | --- | --- | --- | --- | --- |
| C = | w(x, | y)  |     |     |     |     |
|     |      | ê   |     |     | ú   |     |
for gradients (usually
2
|     |       |     | I I | I   |     |                     |
| --- | ----- | --- | --- | --- | --- | ------------------- |
|     |       | ê   |     |     | ú   | Gaussian weighting) |
|     |       | ë   |     |     | û   |                     |
|     | x,yÎR |     | x y | y   |     |                     |
This is actually a summation of the image gradient products over a
neighbourhood, R, of point (x,y).
| I   |     |     |     | S I |     |     |
| --- | --- | --- | --- | --- | --- | --- |
E.g.      is the gradient in x direction,           is its sum in R.
| x   |     |     |     |     | x   |     |
| --- | --- | --- | --- | --- | --- | --- |
R

for i=1:height_of_R

 for j=1:width_of_R

     Ix=Ix+(R(i,j+1)-R(i,j-1));

 end
end
17

Corner Detection
| The two eigenvalues of C,  |          | (      |       | )2 (     | )   |
| -------------------------- | -------- | ------ | ----- | -------- | --- |
|                            | SI2 + SI | 2 + SI | 2 -SI | 2 + 4 SI | I 2 |
|                            | x        | y      | x     | y        | x y |
l =
(λ ,λ ), are always >0
| 1   |     |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- |
| 1 2 |     | (   |     | )2  |     |
( )
|     | SI 2 + | SI 2 - | SI2 -SI | 2 + 4 | SI I 2 |
| --- | ------ | ------ | ------- | ----- | ------ |
and indicate edge strength.
|     | x   | y   | x   | y   | x y |
| --- | --- | --- | --- | --- | --- |
l =
2
2
(a) Feature-free area. Both eigenvalues are small.
(b) Edge. One of the eigenvalues is small.
(c) Corner. Both eigenvalues are large.
Figure source: Bastanlar, Y., Yardimci, Y. (2008). Corner validation based on extracted corner
18
properties, Computer Vision and Image Understanding, vol.112, pp.243-261.

Corner Detection
Tomasi-Kanade1 selects the corners whose
minimum eigenvalue is greater than a threshold.
Harris-Stephens2 use the following measure:
2
| M   | =   | Det(C) |     |     | - k | ×Trace | (C)  | =    |     |
| --- | --- | ------ | --- | --- | --- | ------ | ---- | ---- | --- |
|     |     |        |     | (   |     | )      | (    |      | )   |
|     |     |        |     |     |     | 2      |      |      | 2   |
|     | 2   |        | 2   |     |     |        |      | 2    | 2   |
| SI  |     | × SI   | -   | SI  | I   | - k    | × SI | + SI |     |
|     | x   |        | y   |     | x   | y      |      | x    | y   |
(k – empirical constant, k = 0.04-0.06)

1 Tomasi, C., Kanade, T. (1991). Shape and motion from image streams, Carnegie Mellon Univ. Tech. Report.
2 Harris, C.G., Stephens, M. (1988). A combined corner and edge detector. Fourth Alley Vision Conference.
19

Harris Corner Detector
λ
2 “Edge”
“Corner”
• M depends only on M < 0
M > 0
eigenvalues of C
• M is large for a corner
• M is negative with
large magnitude for an
edge
• |M| is small for a flat “Edge”
“Flat”
region M < 0
|M| small
λ
1
20

Harris Corner Detector: Workflow
21

Harris Corner Detector: Workflow
Compute corner response M for each pixel (location)
22

Harris Corner Detector: Workflow
Find points with large corner response: M>threshold
23

Harris Corner Detector: Workflow
Take only the points of local maxima of M
24

Harris Corner Detector: Workflow
25

Corner Detection:
Another Visual Example
Figure source: Bastanlar, Y., Yardimci, Y. (2008). Corner validation based on extracted corner
26
properties, Computer Vision and Image Understanding, vol.112, pp.243-261.

SUSAN Corner Detector
SUSAN1, a radically different interest point detector.
• An area (called USAN) is defined by the pixels
having intensity similar to that of the nucleus.
• USAN: Univalue Segment Assimilating Nucleus
• Near a corner, USAN significantly decreases and
attains a local minimum at the corner point.
– intensity difference threshold is used to assure the corner has a min contrast
– geometrical threshold decides whether a local minimum is a corner point
27
1 Smith, S.M., Brady, M., SUSAN – a new approach to low level image processing, Int. Jour. of Comp. Vision, 1997.

Corner Detection
| Tomasi-Kanade      | Harris-Stephens    | SUSAN              |
| ------------------ | ------------------ | ------------------ |
| (first 50 corners) | (first 50 corners) | (first 50 corners) |
Figure source: Bastanlar, Y., Yardimci, Y. (2008). Corner validation based on extracted corner
28
properties, Computer Vision and Image Understanding, vol.112, pp.243-261.

Corner Detection:
Some Important Properties
Rotation Invariance
Direction of the eigenvectors change but eigenvalues
remain the same.
Therefore, min. eigenvalue (Tomasi-Kanade) and
corner response M (Harris-Stephens) are invariant to
image rotation.
SUSAN is supposed to be rotation invariant as well.
29

Corner Detection:
Some Important Properties
Scale Invariance
magnification
Corner
All points will be
classified as edges
The detectors we have seen so far (TK, Harris, SUSAN)
are not scale invariant. SIFT1 is scale invariant.
1 D.Lowe, “Distinctive Image Features from Scale-Invariant Keypoints”, IJCV 2004. 30

Scale Invariance
One way to obtain scale invariance is:
1) Build a Gaussian pyramid
(that is an image smoothed and downsampled iteratively)
2) For each level in the pyramid
- compute feature response (e.g. Harris, Laplacian)
- if a response is maximum locally and cross-scale save it
31

Scale Invariance: SIFT
Another method, SIFT1, uses extrema in
Difference of Gaussian (DoG) to find keypoints
Figure source: http://aishack.in/tutorials/sift-scale-invariant-feature-transform-log-approximation/
32
1 D.Lowe, “Distinctive Image Features from Scale-Invariant Keypoints”, IJCV 2004.

Scale Invariance: SIFT
Q. Why DoG?
A. It’s response is like
Laplacian, so can be used
for extrema detection.
33

Scale Invariance: SIFT
Look for local maxima in position-scale space of DoG
34

Scale Invariance: SIFT
Result:
Descriptors with
maximal scale
response
Larger circles = larger scale
35

Corner Detection:
Some Important Properties
Repeatibility Rate
is a quality of a corner detector.
The ratio of how many of the
corners are found in another
image of the same scene.
Repeatability of Harris detector
for different rotation angles is high
36
Source: C.Schmid et.al. “Evaluation of Interest Point Detectors”. IJCV 2000

Corner Detection:
Some Important Properties
Repeatability of Harris detector
for different scale changes.
Repeatability decreases as the
scale factor increases.
37
Source: C.Schmid et.al. “Evaluation of Interest Point Detectors”. IJCV 2000

Interest Point Matching
How do we match corners/regions across images?
We can take a patch in one image (I ) and compare it
0
with different alternatives in the second image (I ) by
1
taking the intensity difference between their pixels.
We assume that the best match has the minimum error.
SSD (sum of squared differences)
An error measure
Next week, we will see a better way:
Building descriptors to match interest points.
38

Feature Tracking
Feature tracking is the problem of matching features
(e.g. corners) frame to frame in long sequences of
images.
Input to such an algorithm is features (e.g. corners)
-The first image is captured at time t
and the second image at time t + τ.
-The image taken at time t + τ
is I(x,y,t+τ).
-The basic assumption is
I(x,y,t) = I(x+∆x, y+∆y, t+τ)
-Tracker estimates ∆x and ∆y
39

Feature Tracking
KLT(Kanade-Lucas-Tomasi) feature tracker1 is one
of the popular algorithms
a b
KLT result on highway video sequences
a) Features on the first image frame of video
b) Features on the last image frame of video
c) Needle diagram of the video sequences c
1 C. Tomasi and T. Kanade, “Shape and Motion from Image Streams: a Factorization Method
Part 3 Detection and Tracking of Point Features”, Carnegie Mellon University Technical Report
40
CMU-CS-91-132, April 1991.