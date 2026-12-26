CENG 391
Introduction to Image
Understanding:
Spatial Filtering

Neighbourhood Operations
Spatial filters simply operate
on a neighbourhood
Origin x
of pixels under
consideration.
Neighbourhoods are
mostly a rectangle
around a central pixel. (x, y)
Neighbourhood
Any size rectangle
and any shape filter
are possible.
y Image f (x, y)
2

The Spatial Filtering Process
Origin x
|     | a b | c   | r s | t   |
| --- | --- | --- | --- | --- |
*
|     | d e             | f   | u v    | w   |
| --- | --------------- | --- | ------ | --- |
|     | g h             | i   | x y    | z   |
|     | Original Image  |     | Filter |     |
Simple 3x3
Pixels
e 3x3 Filter
Neighbourhood
|     | e  =  v*e +   |     |     |     |
| --- | ------------- | --- | --- | --- |
processed
|     |     | r*a + s*b + t*c +   |     |     |
| --- | --- | ------------------- | --- | --- |
|     |     | u*d + w*f +         |     |     |
| y   |     | x*g + y*h + z*i     |     |     |
Image f (x, y)
The above is repeated for every pixel in the original
image to generate the filtered image.
3

Spatial Filtering: Equation Form
a b
å å
g(x, y) = w(s,t) f (x + s, y + t)
s=-at=-b
Filtering can be given in
equation form as shown
above.
Notations are based on the
image shown on the left.
4

Image Smoothing: Averaging Filter
One of the simplest spatial filtering operations we
can perform is a smoothing operation
– Simply average all of the pixels in a
neighbourhood around a central value
– Especially useful
in removing noise
from images
| 1/  | 1/  | 1/        |
| --- | --- | --------- |
| 9   | 9   | 9 Simple  |
– Also useful for
highlighting gross   averaging
| 1/  | 1/  | 1/  |
| --- | --- | --- |
detail filter
| 9   | 9   | 9   |
| --- | --- | --- |
| 1/  | 1/  | 1/  |
| 9   | 9   | 9   |
5

Smoothing Spatial Filtering
Origin x
1/ 1/ 1/
|     |     | 104 100 | 108 |     |
| --- | --- | ------- | --- | --- |
9 9 9
*
1/ 1/ 1/
|     |     | 99 106 | 98  |     |
| --- | --- | ------ | --- | --- |
9 9 9
1/ 1/ 1/
|     |     | 95 90 | 85  |     |
| --- | --- | ----- | --- | --- |
9 9 9
|     |     | Original Image  |     | Filter |
| --- | --- | --------------- | --- | ------ |
11/04110/0110/8
Simple 3x3  9 9 9 3x3 Smoothing
Pixels
19/9 11/096 19/8
Neighbourhood 9 9 Filter
19/5 19/0 18/5
9 9 9
|     | e =   | 1/ *106 +   |     |     |
| --- | ----- | ----------- | --- | --- |
9
|     |     | 1/ *104 +  | 1/ *100 +  | 1/ *108 +   |
| --- | --- | ---------- | ---------- | ----------- |
|     |     | 9          | 9          | 9           |
|     |     | 1/ *99 +   | 1/ *98 +   |             |
|     |     | 9          | 9          |             |
y
| Image f (x, y) |     | *95 +  | *90 +  | *85  |
| -------------- | --- | ------ | ------ | ---- |
|                |     | 1/     | 1/     | 1/   |
|                |     | 9      | 9      | 9    |
   = 98.3333
The above is repeated for every pixel in the original
image to generate the smoothed image
6

Image Smoothing Example
The image at the top left
is an original image of
size 500x500 pixels.
The subsequent images
show the image after
filtering with an averaging
filter of increasing sizes:
3, 5, 9, 15 and 35
Notice how detail begins
to disappear.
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

Image Smoothing Example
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

Image Smoothing Example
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

Image Smoothing Example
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

Image Smoothing Example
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

Image Smoothing Example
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

Image Smoothing Example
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

Another Smoothing Example
By smoothing the original image we get rid of lots
of the finer detail which leaves only the gross
features for thresholding.
Original Image Smoothed Image Thresholded Image
14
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

Weighted Smoothing Filters
More effective smoothing filters can be generated
by allowing different pixels in the neighbourhood
different weights in the averaging function.
– Pixels closer to the
central pixel are more
|            | 1/  | 2/  | 1/  |
| ---------- | --- | --- | --- |
| important  | 16  | 16  | 16  |
– Often referred to as a
|     | 2/  | 4/  | 2/  |
| --- | --- | --- | --- |
|     | 16  | 16  | 16  |
weighted averaging
|     | 1/  | 2/  | 1/  |
| --- | --- | --- | --- |
|     | 16  | 16  | 16  |
Weighted filter
15

Gaussian Smoothing Filters
If the weights are determined so that they fit a
Gaussian function (highest in the central and
decreasing outwards), it is called a Gaussian filter.
Note: Also will be referred to as Gaussian low-pass filter in
frequency domain filtering.
16

Median Filters
This is a spatial filter whose response is based on
ordering (ranking) the pixels in the neighborhood.
Median filter replaces the value of the
pixel by the median intensity
in the neighborhood.
|     | 3   | 7   | 4   |
| --- | --- | --- | --- |
Median filters are particularly
| effective to impulse noise also   | 9   | 16  | 5   |
| --------------------------------- | --- | --- | --- |
called as salt and pepper noise.
|     | 6   | 2   | 8   |
| --- | --- | --- | --- |
The median of
3x3 neighborhood
17

Averaging Filter vs. Median Filter
Example
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
| Original Image         | Image After      | Image After   |
| ---------------------- | ---------------- | ------------- |
| With Salt&Pepper Noise | Averaging Filter | Median Filter |
Averaging Filter and Median Filter to remove
impulse (salt&pepper) noise from an image.
18

Averaging Filter vs. Median Filter
Example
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

Averaging Filter vs. Median Filter
Example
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

Averaging Filter vs. Median Filter
Example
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

Strange Things Happen At The Edges!
At the edges of an image we are missing pixels to
form a neighbourhood
Origin x
e e
e
e
e e e
y Image f (x, y)
22

Strange Things Happen At The Edges!
(cont…)
There are a few approaches to deal with missing
edge pixels:
– Pad (expand) the image with extra pixels
• Typically with either all white or all black pixels
– Replicate border pixels
– Truncate the image (after applying the filter)
– Allow pixels wrap around the image
• Can cause some strange image artefacts
23

Strange Things Happen At The Edges!
(cont…)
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

Sharpening Spatial Filters
Previously we have looked at smoothing filters
which remove fine detail
Sharpening spatial filters seek to highlight fine
detail
– Remove blurring from images
– Highlight edges
Sharpening filters are based on spatial
differentiation
25

Spatial Differentiation
Differentiation measures the rate of change of a
function.
Let’s consider a simple 1-dimensional example:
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

Spatial Differentiation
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
A B

1st Derivative
The formula for the 1st derivative of a function is as
follows:
¶f
= f (x +1) - f (x)
¶x
It’s just the difference between subsequent values
and measures the rate of change of the function.
28

1st Derivative (cont…)
Image Strip
7
5
4
2
0
1st Derivative
7
5
4
2
0
-2
-4
-5
-7
29

2nd Derivative
The formula for the 2nd derivative of a function is as
follows:
Simply takes into account the values both before
and after the current value.
30

2nd Derivative (cont…)
Image Strip
7
5
4
2
0
2nd Derivative
9
6
3
0
-3
-6
-9
-12
31

Image, 1st Derivative, 2nd Derivative
Image Strip
7
5
4
2
0
1st Derivative
7
5
4
2
0
-2
-4
-5
-7
2nd Derivative
9
6
3
0
-3
-6
-9
-12
32

Using Second Derivatives for Image
Enhancement
The 2nd derivative is more useful for image
enhancement than the 1st derivative
– Stronger response to fine detail such as thin lines
and isolated points.
– Simpler implementation.
– 1st order derivatives generally respond stronger to a
gray level step (edge).
The first sharpening filter we will look at is the
Laplacian
– Isotropic (rotation invariant)
– One of the simplest sharpening filters
33

The Laplacian
The Laplacian is defined as follows:
2 2
|     |     | ¶ f | ¶ f |     |     |
| --- | --- | --- | --- | --- | --- |
2
|     | Ñ f | =   | +   |     |     |
| --- | --- | --- | --- | --- | --- |
|     |     | 2   | 2   |     |     |
|     |     | ¶x  | ¶y  |     |     |
where the partial 2nd order derivative in the  x
direction is defined as follows:
2
¶ f
| = f (x | +1, | y) + f (x | -1, y) | - 2 | f (x, y) |
| ------ | --- | --------- | ------ | --- | -------- |
2
¶x
y
and in the   direction as follows:
¶ 2 f
| = f (x, | y +1) | + f (x, | y -1) | - 2 | f (x, y) |
| ------- | ----- | ------- | ----- | --- | -------- |
¶y 2
34

The Laplacian (cont…)
So, the Laplacian can be given as follows:
We can easily build a filter based on this:
0 1 0
1 -4 1
0 1 0
35

The Laplacian (cont…)
Applying the Laplacian to an image we get a new
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
image that highlights edges and other
discontinuities
| Original  | Laplacian      | Laplacian       |
| --------- | -------------- | --------------- |
| Image     | Filtered Image | Filtered Image  |
(scaled for display)
36

But That Is Not Very Enhanced!
The result of Laplacian filtering is
not an enhanced image
We have to do more work in order
to get our final image
Subtract the Laplacian result from
the original image to generate our
final sharpened enhanced image
Laplacian
Filtered Image
(scaled for display)
37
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
2 g(x, y) = f (x, y) - Ñ f

Laplacian Image Enhancement
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
-
=
| Original  | Laplacian      | Sharpened  |
| --------- | -------------- | ---------- |
| Image     | Filtered Image | Image      |
In the final sharpened image edges and fine detail are
much more obvious
38

Laplacian Image Enhancement
39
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

Simplified Image Enhancement
The entire enhancement can be combined into a
single filtering operation:
40

Simplified Image Enhancement (cont…)
This gives us a new filter which does the whole job
for us in one step
0 -1 0
-1 5 -1
0 -1 0
41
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

Simplified Image Enhancement (cont…)
42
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

Variants on the Simple Laplacian
There are lots of slightly different versions of the
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
Laplacian that can be used:
| 0 1  | 0         | 1 1  | 1           |
| ---- | --------- | ---- | ----------- |
|      | Simple    |      | Variant of  |
| 1 -4 | 1         | 1 -8 | 1           |
|      | Laplacian |      | Laplacian   |
| 0 1  | 0         | 1 1  | 1           |
-1 -1 -1
-1 9 -1
-1 -1 -1
43

Sharpening Toy Example
|     |     | x   |     |     | x   |
| --- | --- | --- | --- | --- | --- |
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
| 3 7 | 8 9  | 5   | . .   | . .    | .   |
| --- | ---- | --- | ----- | ------ | --- |
| 1 4 | 8 5  | 7   | . -15 | 11 -21 | .   |
| 3 5 | 16 7 | 6   | . -6  | 91 -3  | .   |
| 4 8 | 7 9  | 8   | . 21  | 0 19   | .   |
-1 -1 -1
| 4 7 | 5 6 | 7   | . . | . . | .   |
| --- | --- | --- | --- | --- | --- |
-1 9 -1
| y   |     | y   |     |     |     |
| --- | --- | --- | --- | --- | --- |
-1 -1 -1
Sharpening filter
44

Edge Detection
An edge is a set of connected pixels that lie on the
boundary between two regions.
45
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

Edges & Derivatives
We use derivatives
to interpret
discontinuities.
46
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

Derivatives & Noise
Derivative based edge detectors are extremely
sensitive to noise. Often, image is smoothed
before edge detection to reduce the effect of noise.
47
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
Without noise
Edge is corrupted by Gaussian noise
with σ = 0.1 intensity levels
Edgeintensityprofile Firstderivative Secondderivative

Derivatives & Noise
48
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
Edge is corrupted by Gaussian noise
with σ = 1.0 intensity levels
Edge is corrupted by Gaussian noise
with σ = 10.0 intensity levels
Edgeintensityprofile Firstderivative Secondderivative

49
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
Image Gradient (1st Derivative)
Ñf
é¶f ù
(x, y)
ég ù ê ú
¶x
x
Ñf = =
ê ú ê ú
¶f
g
ë û ê ú
y
ê ¶y ú
ë û
é g ù
-1 y
a(Ñf ) = tan
ê ú
g
ë û
x

Image Gradient (1st Derivative)
E.g.
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
|     |     | é¶f | ù   |     |
| --- | --- | --- | --- | --- |
|     | ég  | ê   | ú   |     |
|     |     | ù   | é   | 1 ù |
¶x
x
| Ñf  | =   | = ê | ú = |     |
| --- | --- | --- | --- | --- |
|     | ê   | ú   | ê   | ú   |
¶f
g
-1
|     |     |     | ë   | û   |
| --- | --- | --- | --- | --- |
|     | ë   | û ê | ú   |     |
y
|     |     | ê¶y | ú   |     |
| --- | --- | --- | --- | --- |
|     |     | ë   | û   |     |
Direction of image gradient:
|     |     |     | é g | ù   |
| --- | --- | --- | --- | --- |
-1 y
|     | a(Ñf ) | = tan |     |     |
| --- | ------ | ----- | --- | --- |
|     |        |       | ê   | ú   |
g
|     |     |     | ë   | û   |
| --- | --- | --- | --- | --- |
x
-1ù
é
-1
| a=  | tan |     | = -45° | = 135° |
| --- | --- | --- | ------ | ------ |
ê ú
1
ë û
50

Image Gradient (1st Derivative)
Ñf
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
2 2
| M (x, | y) = | mag | (Ñf | ) = g | + g |     |
| ----- | ---- | --- | --- | ----- | --- | --- |
x y
2 2
|     |     | M   | (x, y) | = g | + g = | 2   |
| --- | --- | --- | ------ | --- | ----- | --- |
x y
51

1st Derivative Filtering
You can design a 3x3 filter by assigning different
weights to its entries.
| Let z | , z , .., z | denote the intensities   |     |     | z z | z   |
| ----- | ----------- | ------------------------ | --- | --- | --- | --- |
|       | 1 2         | 9                        |     |     | 1 2 | 3   |
of pixels in the 3x3 neighbourhood:
|     |     |     |     |     | z z | z   |
| --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | 4 5 | 6   |
|     |     |     |     |     | z z | z   |
|     |     |     |     |     | 7 8 | 9   |
where,
| z  denotes the center point, f(x,y), z |     |     |     |  denotes f(x-1,y-1).  |     |     |
| -------------------------------------- | --- | --- | --- | --------------------- | --- | --- |
5 1
|        | 0   | 0 0 |            |              |        |     |
| ------ | --- | --- | ---------- | ------------ | ------ | --- |
| E.g.:  |     |     | computes g |  only with z |  and z | .   |
|        | -1  | 0 1 |            |              |        |     |
|        |     |     |            | x            | 6      | 4   |
|        | 0   | 0 0 |            |              |        |     |
52

More Decent Filters
Sobel filters:
|     |     |     |     |     | -1  | -2  | -1  |         |     | -1 0 | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ---- | --- | --- |
|     |     |     |     |     |     |     |     |    and  |     |      |     |     |
|     |     |     |     |     | 0   | 0   | 0   |         |     | -2 0 | 2   |     |
|     |     |     |     |     | 1   | 2   | 1   |         |     | -1 0 | 1   |     |
First one is for y direction, second one is for x.
|     |     |     |      |      |     |     |     |      |      |       | z z | z   |
| --- | --- | --- | ---- | ---- | --- | --- | --- | ---- | ---- | ----- | --- | --- |
|     |     |     |      |      |     |     |     |      |      |       | 1 2 | 3   |
|     |     | g   | = (z | + 2z |     | + z | ) - | (z   | + 2z | + z ) | z z | z   |
|     |     | y   | 7    |      | 8   | 9   |     | 1    | 2    | 3     | 4 5 | 6   |
|     |     |     |      |      |     |     |     |      |      |       | z z | z   |
|     |     | g = | (z   | + 2z | +   | z   | ) - | (z + | 2z + | z )   | 7 8 | 9   |
|     |     | x   | 3    |      | 6   | 9   |     | 1    | 4    | 7     |     |     |
Other options:
53

Sobel Toy Example
-1 0 1
-2 0 2
-1 0 1
Sobel-x filter
54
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
x
120 120 120
50 100 50
10 20 10
?
-1 -2 -1
y
0 0 0
1 2 1
Sobel-y filter

Edge Detection Example
55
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
Original Image Horizontal Gradient Component (Sobel)
Vertical Gradient Component (Sobel) Combined Edge Image (Sobel)

Edge Detection Example
56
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

Edge Detection Example
57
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

Edge Detection Example
58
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

Edge Detection Example
59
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

Edge Detection Problems
One major problem with edge detection is that
there is too much detail in the result image.
For example, the brickwork in the previous
example.
One way to overcome this is to smooth images
prior to edge detection.
Remember, image smoothing is also preferred to
reduce the effect of noise.
60

Edge Detection Example with
Smoothing
Original Image Horizontal Gradient Component
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
| Vertical Gradient Component | Combined Edge Image (Sobel) | 61  |
| --------------------------- | --------------------------- | --- |

Canny Edge Detector
Has a more complex algorithm but results are
superior to the methods discussed so far.
Step 1: Smooth the input image with a Gaussian
filter.
Step 2: Compute the gradient magnitude and
gradient angle for each pixel. Generate a gradient
magnitude image.
Step 3: Apply non-maxima suppression to the
gradient image (using gradient angles). I.e. only
maximum values along the gradient is accepted.
62

Canny Edge Detector
Step 4: Weak ‘edge alarms’
are eliminated with
thresholding. But a double
thresholding is applied
followed by a connectivity
analysis. Weak edges are
preserved if they are
continuations of strong
edges.
E.g B and C are weak
edges.
63

Canny Edge Detector
Thresholded
gradient of
smoothed
image
64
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
Canny edge
detector
Laplacian of Gaussian

Canny Edge Detector
Thresholded
gradient of
smoothed
image
65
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
Another
example:
Canny edge
detector
Laplacian of Gaussian

Combining Spatial Enhancement
Methods
Successful image enhancement
is typically not achieved using a
single operation.
Rather we combine a range of
techniques in order to achieve a
final result.
This example will focus on
enhancing the bone scan.
66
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

Combining Spatial Enhancement
Methods (cont…)
67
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
Sobel filter of
bone scan (a)
(a)
(b)
Laplacian of
bone scan (a)
(c)
Sharpened version of
bone scan achieved
(d)
using (a) and (b)

Combining Spatial Enhancement
Methods (cont…)
68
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
Applying a (h)
power-law trans.
Sharpened image to (g)
which is sum of (a)
(g)
and (f)
The product of (c)
and (e) which to be
(f)
used as a mask
(e)
Image (d) smoothed with
a 5x5 averaging filter

Combining Spatial Enhancement
Methods (cont…)
Compare the original and final images
69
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

Summary
In this lecture we looked at:
– Spatial filtering
– Smoothing filters
– Median filter
– What happens at the edges?
– 1st and 2nd derivatives
– Laplacian for image sharpening
– Edge detection
– Combining filtering techniques
70