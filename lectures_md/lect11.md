CENG 391
Introduction to Image
Understanding:
Morphological Operations

Contents
In this lecture we will consider
– What is morphology?
– Simple morphological operations
– Compound operations
– Morphological algorithms
2

What Is Morphology?
Morphological image processing describes a range
of image processing techniques that deal with the
shape (or morphology) of features in an image.
The term morphology is also used in meaning of
morphological processing.
Morphological operations are typically applied to
remove imperfections introduced during
segmentation, and so typically operate on binary
images.
3

Quick Example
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
Image after segmentation Image after segmentation and
morphological processing

Structuring Elements, Hits & Fits
B Structuring Element
Fit: All on pixels in the
structuring element cover
on pixels in the image
A
Hit: Any on pixel in the
C
structuring element covers
an on pixel in the image
All morphological processing operations are based
on these simple ideas
5

Structuring Elements
Structuring elements can be any size and form any
shape.
However, for simplicity symmetric elements with
their origin in the middle pixel are preferred.
|     |     |     |     |     |     | 0 0 | 1 0 | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1   | 1   | 1   | 0   | 1   | 0   |     |     |     |
|     |     |     |     |     |     | 0 1 | 1 1 | 0   |
|     |     |     |     |     |     | 1 1 | 1 1 | 1   |
| 1   | 1   | 1   | 1   | 1   | 1   |     |     |     |
|     |     |     |     |     |     | 0 1 | 1 1 | 0   |
| 1   | 1   | 1   | 0   | 1   | 0   |     |     |     |
|     |     |     |     |     |     | 0 0 | 1 0 | 0   |
6

Fitting & Hitting
| 0 0 | 0 0 | 0 0 | 0 0 | 0 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
1 1 1
| 0 0 | 0 1 | 1 0 | 0 0 | 0 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
1 1 1
|     | B   |     |     | C   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
| 0 0 | 1 1 | 1 1 | 1 0 | 0 0 | 0 0 |     |
1 1 1
| 0 1 | 1 1 | 1 1 | 1 1 | 0 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
Structuring
Element 1
| 0 1 | 1 1 | 1 1 | 1 1 | 0 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
| 0 0 | 1 1 | 1 1 | 1 1 | 0 0 | 0 0 |     |
0 1 0
| 0 0 | 1 1 | 1 1 | 1 1 | 1 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
1 1 1
A
| 0 0 | 1 1 | 1 1 | 1 1 | 1 1 | 1 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
0 1 0
| 0 0 | 0 0 | 0 1 | 1 1 | 1 1 | 1 0 | Structuring  |
| --- | --- | --- | --- | --- | --- | ------------ |
Element 2
| 0 0 | 0 0 | 0 0 | 0 0 | 0 0 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- |
7

Fundamental Operations
Fundamentally morphological image processing is
quite like spatial filtering.
The structuring element is moved across every
pixel in the original image to generate a pixel in
new processed image.
The value of this new pixel depends on the
operation performed.
There are two basic morphological operations:
erosion and dilation.
8

Erosion
| Erosion of image  |     |     | f  by structuring element  | s  is given  |
| ----------------- | --- | --- | -------------------------- | ------------ |
by:
|     |    f  | s   |     |     |
| --- | ----- | --- | --- | --- |

The structuring element  s  is positioned with its
x, y
| origin at ( |     | ) and the new pixel value is  |     |     |
| ----------- | --- | ----------------------------- | --- | --- |
determined using the rule:
ì1  if s fits  f
|     |     | g(x, | y) = |     |
| --- | --- | ---- | ---- | --- |
í
0  otherwise
î
9

Erosion Example
Original Image Processed Image With Eroded Pixels
Structuring Element
10

Erosion Example
Original Image Processed Image
Structuring Element
11

Erosion Example 1
| Original image | Erosion by 3*3      | Erosion by 5*5      |
| -------------- | ------------------- | ------------------- |
|                | square structuring  | square structuring  |
|                | element             | element             |
Watch out: In these examples 1 refers to a black pixel!
12

Erosion Example 2
After erosion
Original
with a disc of
image
radius 10
After erosion After erosion
with a disc of with a disc of
radius 5 radius 20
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

What Is Erosion For?
Erosion can split apart joined objects
Erosion can strip away extrusions
Watch out: Erosion shrinks objects
14

Dilation
|                    |     |     | f                        | s     |
| ------------------ | --- | --- | ------------------------ | ----- |
| Dilation of image  |     |     |  by structuring element  |  is   |
given by
|     |     | f     s  |     |     |
| --- | --- | -------- | --- | --- |
Å
The structuring element  s  is positioned with its
x, y
| origin at ( |     | ) and the new pixel value is  |     |     |
| ----------- | --- | ----------------------------- | --- | --- |
determined using the rule:
ì1 if s hits  f
|     |     | g(x, | y) = |     |
| --- | --- | ---- | ---- | --- |
í
0 otherwise
î
15

Dilation Example
Original Image Processed Image
Structuring Element
16

Dilation Example
Original Image Processed Image With Dilated Pixels
Structuring Element
17

Dilation Example 1
Dilation by 3*3 Dilation by 5*5
Original image
square structuring square structuring
element element
18

Dilation Example 2
Original image After dilation
Structuring element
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

What Is Dilation For?
Dilation can repair breaks
Dilation can repair intrusions
Watch out: Dilation enlarges objects
20

Compound Operations
More interesting morphological operations can be
performed by combining erosions and dilations.
The most widely used types of these compound
operations are:
– Opening
– Closing
21

Opening
|                       |     |     | f                        | s   |
| --------------------- | --- | --- | ------------------------ | --- |
| The opening of image  |     |     |  by structuring element  | ,   |
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
f s
| denoted  |     is simply an erosion followed by a  |     |     |     |
| -------- | --------------------------------------- | --- | --- | --- |
○
dilation:
|     |  f s = (f  | s)    s |     |     |
| --- | ---------- | ------- | --- | --- |

|     |   ○   |    | Å   |     |
| --- | ----- | --- | --- | --- |
Original shape
After opening
Note: A disc shaped structuring element is used.
22

Opening
Same example with intermediate step:
Original shape
After erosion
After dilation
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

Opening
Original Image Image After Opening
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
Opening
- breaks narrow links, without shrinking objects
- eliminate thin protrusions, without shrinking objects
- smooths the surface (depends on structuring element)

Opening Example
Original Image After erosion
Structuring Element
25

Opening Example
Original Image After erosion
Structuring Element
26

Opening Example
Original Image Final Processed Image
Structuring Element
27

Closing
|                       |     |     | f                        | s   |
| --------------------- | --- | --- | ------------------------ | --- |
| The closing of image  |     |     |  by structuring element  | ,   |
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
•
| denoted  | f    s  | is simply a dilation followed by an  |     |     |
| -------- | ------- | ------------------------------------ | --- | --- |
erosion
|     | f  • s = (f    s) |     | s   |     |
| --- | ----------------- | --- | --- | --- |
|     |                   | Å  |     |     |
Original shape
After closing
Note: A disc shaped structuring element is used
28

Closing
Same example with intermediate step:
Original shape
After dilation
After erosion
29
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

Closing Example
Original Image Image After Closing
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
Closing
- merges close elements without enlarging objects
- eliminate thin gulfs and small holes, without enlarging
- smooths the surface (depends on structuring element)

Closing Example
Original Image
Structuring Element
31

Closing Example
Original Image After dilation
Structuring Element
32

Closing Example
Original Image Final Processed Image
Structuring Element
33

Morphological Processing Example
34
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
Some of the
gaps were
removed.
Noise is eliminated,
but gaps occured
on the fingerprint

Morphological Algorithms
Using the simple technique we have looked at so
far we can begin to consider some more interesting
morphological algorithms.
We will look at:
– Boundary extraction
– Region filling
– Extraction of connected components
– Skeleton extraction
35

Boundary Extraction
Extracting the boundary of an object is often
extremely useful.
The boundary can be given simply as
β(A) = A – (AB)
36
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

Boundary Extraction Example
A simple image and the result of performing boundary
extraction using a square 3x3 structuring element.
Original Image Extracted Boundary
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

Boundary Extraction Example
Real-world Usage:
• Industrial quality control: Detect cracks, chips, edge defects
• Medical imaging: Tumor analysis, Organ shape measurement
• Robotics: Collision avoidance
38

Region Filling
Given a pixel inside a boundary, region filling
attempts to fill inside the boundary with object
pixels (whites).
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
Given a point inside
here, can we fill the
whole circle?

Region Filling (cont…)
The key equation for region filling is
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
c
|         | X =                                              | ( X | Å B) | Ç A |      k | = 1,2,3..... |
| ------- | ------------------------------------------------ | --- | ---- | --- | ------ | ------------ |
|         | k                                                | k-1 |      |     |        |              |
| where X |  is simply the starting point inside the gap, B  |     |      |     |        |              |
0
is a simple structuring element, Ac is the complement
of A, where A is the image (not the gap or the object).
This equation is applied repeatedly until convergence,
| where X |  is equal to X |     |     | .   |     |     |
| ------- | -------------- | --- | --- | --- | --- | --- |
|         | k              |     | k-1 |     |     |     |
Finally the result is unioned with the original boundary.
40

Region Filling Step By Step
Start with X
.
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI 0
Repeat
c
| X = | ( X | Å B) | Ç A |
| --- | --- | ---- | --- |
| k   | k-1 |      |     |
until
| X = | X   |     |     |
| --- | --- | --- | --- |
| k   | k-1 |     |     |
Final step:
| X   | È A |     |     |
| --- | --- | --- | --- |
final
41

Region Filling Example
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
Original Image One Region All Regions
Filled Filled
Is this result better than ‘closing’?

Region Filling Example
Real-world Usage:
• Industrial inspection: Remove shadows inside objects
• Medical imaging: Remove gaps caused by low contrast
43

Extraction of Connected
Components
Equation for connected component extraction is
| X = | ( X | Å B) | Ç A     k | = 1,2,3..... |
| --- | --- | ---- | --------- | ------------ |
| k   | k-1 |      |           |              |
where X  is simply a starting point inside the object,
0
B is the structuring element, A is the original image.
For one object, this equation is applied repeatedly
until X  is equal to X
.
| k   |     | k-1 |     |     |
| --- | --- | --- | --- | --- |
For another object, it has to start from an inside point
again.
44

Extraction of Connected
Components
| A   |     | X   |     |     |
| --- | --- | --- | --- | --- |
Original Image ( )
0

Structuring
|     | X = | ( X | Å B) | Ç A |
| --- | --- | --- | ---- | --- |
| B   | k   | k-1 |      |     |
Element ( )
45

Extraction of Connected
Components
| X   | X   |  (final for object 1) |     |     |
| --- | --- | --------------------- | --- | --- |
1 4
|     | X = | ( X | Å B) | Ç A |
| --- | --- | --- | ---- | --- |
Structuring
|     | k   | k-1 |     |     |
| --- | --- | --- | --- | --- |
B
Element ( )
46

Extraction of Connected
Components
After an object is labeled,
procedure continues with
other unlabeled pixels. Final result.
47

Extraction of Connected
Components
Real-world Usage:
• Manufacturing: Count defective items on a conveyor belt
• Traffic analysis: Count vehicles or pedestrians
48

Skeleton Extraction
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
Original Image Structuring Extracted
element passed
Skeleton
Structuring along the image
Element

Skeleton Extraction
Real-world Usage:
• Road extraction: Centerline of roads from satellite images
• Crack analysis: Measure crack length & direction
50

Summary
The purpose of morphological processing is
primarily to remove imperfections and to extract
certain properties from objects.
The basic operations are erosion and dilation.
Using the basic operations we can perform opening
and closing.
More advanced morphological operations can then
be implemented using combinations of these.
51