CENG 391
Introduction to Image
Understanding:
Image Segmentation

Contents
• Today we will look at the problem of
segmentation.
• In particular we will look at:
– Basic Global Thresholding
– Otsu’s Method of Global Thresholding
– Segmentation using Watersheds
– Region-based Segmentation
2

The Segmentation Problem
Segmentation attempts to partition the pixels of
an image into groups that strongly correlate with
the objects in an image.
Typically the first step in any automated computer
vision application.
3

Segmentation Examples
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

Thresholding
• We have talked about single value thresholding.
• Single value thresholding can be given
mathematically as follows:
| ì1 if |   f (x, | y) > | T   |
| ----- | ------- | ---- | --- |
g(x, y) =
í
| 0 if |   f (x, | y)  | £ T |
| ---- | ------- | --- | --- |
î
5

Thresholding Example
• Imagine a poker playing robot that needs to
visually interpret the cards in its hand.
Original Image Thresholded Image
6

Thresholding Example
• Wrong thresholds result in unsuccessful
segmentations.
Threshold Too Low Threshold Too High
7

Basic Global Thresholding
• How do we detect threshold value automatically?
• BGT is based on the histogram of an image.
• Partition the image histogram using a single
global threshold.
• The success of this
technique depends on
how well the histogram
can be partitioned.
8

Basic Global Thresholding Algorithm
The basic global threshold, T, is calculated as
follows:
1. Select an initial estimate for T (typically the
average gray level in the image)
2. Segment the image using T to produce two groups
of pixels: G  consisting of pixels with gray levels >
1
T and G  consisting pixels with gray levels ≤ T
2
3. Compute the mean value of gray levels of pixels in
| G  and assign it to µ | . Similarly assign mean value  |     |
| --------------------- | ------------------------------ | --- |
| 1                     | 1                              |     |
| of second group (G    | ) to µ                         | .   |
|                       | 2                              | 2   |
9

Basic Global Thresholding Algorithm
4. Compute a new threshold value:
µ + µ
T = 1 2
2
5. Repeat steps 2 – 4 until the difference in T in
successive iterations, say ∆T, is less than a
predefined value (ε)
This algorithm works very well for finding
thresholds when the histogram is suitable.
10

Thresholding Example
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
| Initial value | µ   | µ   |
| ------------- | --- | --- |
T
|     | 2   | 1   |
| --- | --- | --- |
11

Thresholding Example
12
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
T
Final value

Otsu’s Optimum Global Thresholding
13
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
• Otsu’s method maximizes inter-class variance, i.e.
well-thresholded classes should be distinct.
• Or minimizes the within-class variance.

Otsu’s Optimum Global Thresholding
Simple Otsu’s Example (by min within-class variance)
Source: Otsu’s method for image thresholding
explained and implemented – Muthukrishnan 14

Otsu’s Optimum Global Thresholding
| Foreground  |     |      Background |
| ----------- | --- | --------------- |
Otsu’s method for image thresholding explained and implemented – Muthukrishnan 15

Otsu’s Optimum Global Thresholding
• The value of within-
class variance
remains the same
from 28 and 120.
• It is least at T=28 or
more precisely
between 28 to 120.
• Otsu threshold = 28.
Otsu’s method for image thresholding explained and implemented – Muthukrishnan 16

The Role of Noise in Thresholding
17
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

The Role of Noise in Thresholding
Image smoothing to improve global thresholding
Noisy image with
its histogram.
Noisy image
smoothed using a
5x5 averaging mask
and its histogram.
18

The Role of Illumination
19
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

The Role of Illumination
20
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
As mentioned, uneven illumination can easily upset a
single valued thresholding scheme.

Problems with Single Value
Thresholding
• Single value thresholding only works for bimodal
histograms
• Images with other kinds of histograms need more
than a single threshold
21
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

Problems with Single Value
Thresholding
Example images, for which a single threshold will
not work.
22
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

Segmentation using Morphological
Watersheds
• The concept of watersheds is based on
visualizing an image in 3 dimensions:
Two spatial coordinates versus intensity (height)
• In such a ‘topographic’ interpretation, we first find
points belonging to the regional minimums.
23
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

Segmentation using Morphological
Watersheds
• We start to fill the regions with water and
catchment basins (or watersheds) occur as the
water level rises.
Two stages of flooding:
24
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

Segmentation using Morphological
Watersheds
• As flooding continues, at some point water from
different basins starts to merge.
• At those locations we build dams.
25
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

Segmentation using Morphological
Watersheds
• Further flooding causes more and longer dams.
• When the maximum level of flooding (highest
intensity in the image) is reached, the dams at
that point are the segmentation result.
26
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

Segmentation using Morphological
Watersheds
Example:
27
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

Region Splitting and Merging
First, the image is divided into quadrants recursively.
Then, these splitted regions are merged as long as
they satisfy a condition.
28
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

Region Splitting and Merging
We again define the condition as a predicate (Q).
Different predicates can be defined. Let our predicate be:
         TRUE     if σ > threshold, i.e. standard deviation of pixel
Q =              intensities is higher than a certain threshold
         FALSE   otherwise
| Two adjacent regions R |  and R | are merged only if   |
| ---------------------- | ------ | -------------------- |
|                        | j      | k                    |
29

Region Merging Example
30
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