CENG 391
Introduction to Image
Understanding:
Image Enhancement
(Intensity Transformations)

What Is Image Enhancement?
Image enhancement is the process of making
images more useful.
The reasons for doing this include:
– Highlighting interesting details in images
– Removing noise from images
– Making images more visually appealing
2

Image Enhancement Examples
3

Image Enhancement Examples (cont…)
4

Spatial & Frequency Domains
There are two broad categories of image
enhancement techniques
– Spatial domain techniques
• Direct manipulation of image pixels
– Frequency domain techniques
• Manipulation of Fourier transform or wavelet
transform of an image
For the moment we will concentrate on techniques
that operate in the spatial domain
5

Basic Spatial Domain Image
Enhancement
Most spatial domain enhancement operations can be
reduced to the form
Origin x
g (x, y) = T [ f (x, y)]
where f (x, y) is the
input image, g (x, y) is
the processed image
(x, y)
and T is some
operator defined over
some neighbourhood
of (x, y)
y Image f (x, y)
6

Basic Spatial Domain Image
Enhancement
The simplest spatial domain operations occur when
the neighbourhood is of size 1x1 (the pixel itself).
Then, the operations take the form
s = T ( r )
s
where is the processed image pixel value, g (x, y),
r
and refers to the original image pixel value, f (x, y).
Also called gray-level mapping or point processing.
7

Example: Negative Images
Negative images are useful for enhancing white or
gray detail embedded in dark regions of an image
– Note how much clearer the tissue is in the
negative image of the mammogram below
Original Negative
s = 1.0 - r
Image Image
8

Example: Thresholding
Thresholding transformations are particularly useful
for segmentation in which we want to isolate an
object of interest from a background.
1.0 r > threshold
s =
0.0 r <= threshold
9

Intensity Transformations
This refers to simple thresholding
10

Basic Gray-Level Transformations
There are many
kinds of gray-level
transformations.
Three of the most
common are:
– Linear
• Negative/Identity
– Logarithmic
• Log/Inverse log
– Power law
• nth power/nth root
11

Logarithmic Transformations
The general form of the log transformation is
s = c · log (1 + r)
The log transformation expands the values of dark
pixels (low intensities) while compressing the values
of bright pixels.
The inverse log transformation performs the opposite
transformation.
c
- We usually set to 1.
- The input/output values (r,s) can be in any range.
Before image visualization they should be scaled to
[0-1.0] range.
12

Logarithmic Transformations (cont…)
Log functions are particularly useful when the intensity
values have an extremely large range.
On the left, we see the Fourier transform of an image
with range 0 to 1.5x106. The image is put through a log
transform to reveal more detail. The resulting image
has a range 0 to 6.2.
s = log (1 + r)
13

Logarithmic Transformations (cont…)
| r       |     | 1+r     | log(1+r) |     |
| ------- | --- | ------- | -------- | --- |
| 1500000 |     | 1500001 |          |     |
6.176
| 100000 |     | 100001 |     |     |
| ------ | --- | ------ | --- | --- |
5.000
s = log(1 + r)
| 10000 |     | 10001 |     | 4.000 |
| ----- | --- | ----- | --- | ----- |
| 1000  |     | 1001  |     | 3.000 |
| 100   |     | 101   |     |       |
2.004
|     | 10  |     | 11  |     |
| --- | --- | --- | --- | --- |
1.041
|     | 0   |     | 1   | 0   |
| --- | --- | --- | --- | --- |
14

Power Law Transformations
Power law transformation
γ
Varying gives a family of curves.
has the following form:
s = c · r γ
Either maps a narrow
range of dark values into
a wider range of output
values or vice versa.
Input intensities must
be in the range [0.0,1.0].
Output intensities
comes out in same range.
15

Power Law Example
16

Power Law Example (cont…)
γ = 0.6
17
seitisnetnI
demrofsnarT
1
0,75
0,5
0,25
0
0 0.2 0.4 0.6 0.8 1
Old Intensities

Power Law Example (cont…)
γ = 0.4
18
seitisnetnI
demrofsnarT
1
0,75
0,5
0,25
0
0 0.2 0.4 0.6 0.8 1
Original Intensities

Power Law Example (cont…)
γ = 0.3
19
seitisnetnI
demrofsnarT
1
0,75
0,5
0,25
0
0 0.2 0.4 0.6 0.8 1
Original Intensities

Power Law Example (cont…)
The images to the
right show a magnetic
resonance image (MRI)
s = r 0.6
of a fractured human
spine.
Different γ (gamma)
values highlight different
detail.
This transformation is
also called
Gamma Correction.
20
s
=
r
0.4
s
=
r
0
.3 Power Law Example
21

Power Law Example (cont…)
γ = 5.0
22
seitisnetnI
demrofsnarT
1
0,75
0,5
0,25
0
0 0.2 0.4 0.6 0.8 1
Original Intensities

Power Law Transformations (cont…)
An aerial photo
of a runway is
shown.
s = r 3.0
This time
power law
transforms are
used to darken
the image.
Different curves
highlight
different detail.
23
s
=
r
4.0
s
=
r
5
.0 Image Averaging
Consider a noisy image g
formed by the addition of noise h
to an original image f :
g(x, y) = f (x, y) + h(x, y)
An image is formed by averaging K different noisy
images:
1 K
å
g (x, y) = g (x, y)
i
K
i=1
24

Image Averaging
1 K
å
| g (x, | y) = | g (x, | y)  |     |
| ----- | ---- | ----- | --- | --- |
i
K
i=1
g(x, y)
It can be shown that the expected value of              is
| E[g(x, | y)] = | f (x, | y)  |     |
| ------ | ----- | ----- | --- | --- |
1
|     |     | s 2 | =   | s 2 |
| --- | --- | --- | --- | --- |
And the resultant variance is:
|     |     | g(x,y) |     | h(x,y) |
| --- | --- | ------ | --- | ------ |
K
25

Image Averaging
As K increases, the variance of intensities at each
(x,y)
location   decreases.
| Image corrupted   | Result of averaging  | Result of averaging  |
| ----------------- | -------------------- | -------------------- |
| by Gaussian noise | 8 noisy images       | 64 noisy images      |
26