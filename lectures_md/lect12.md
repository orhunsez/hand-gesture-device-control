CENG 391
Introduction to Image
Understanding:
2D Transformations and
Image Warping

Cloud Gate,
Chicago
2D Transformations and
Image Warping

Image Transformations
• image filtering: change range of image
g(x) = T(f(x))
f f
T
x x
• image warping: change domain of image
g(x) = f(T(x))
f f
T
x x
3

Image Transformations
• image filtering: change range of image
g(x) = T(f(x))
f g
T
• image warping: change domain of image
g(x) = f(T(x))
f
g
T
4

Parametric (global) warping
Examples of parametric warps:
aspect
translation rotation
perspective
cylindrical
affine
5

Parametric (global) warping
T
p' = (x',y')
p = (x,y)
• T is a coordinate-changing transformation: p' = T(p)
• ‘T is global’ means:
– is the same for any point p
– can be described by a number of parameters
• We represent T as a matrix:
p' = Mp
éx'ù é xù
= M
ê ú ê ú
y' y
ë û ë û
6

Scaling
• Scaling a coordinate means multiplying each of its
components by a scalar
• Uniform scaling means this scalar is the same for all
components:
× 2
7

Scaling
• Non-uniform scaling: different scalars per component:
X × 2,
Y × 0.5
8

2D Scaling
| • Scaling operation:  x' = ax |     |     |     |
| ----------------------------- | --- | --- | --- |
| y' = by                       |     |     |     |
• Or, in matrix form:
| é x'ù | éa  | 0ùé | xù  |
| ----- | --- | --- | --- |
=
| ê ú | ê   | úê  | ú   |
| --- | --- | --- | --- |
| y'  | 0   | b   | y   |
| ë û | ë   | ûë  | û   |
scaling matrix S
9

2D Rotation
(x', y')
(x, y)
x' = x cos(θ) – y sin(θ)
θ y' = x sin(θ) + y cos(θ)
10

2D Rotation
x = r cos (φ)
y = r sin (φ)
x' = r cos (φ + θ)
(x', y')
y' = r sin (φ + θ)
Trig Identity…
(x, y)
x' = r cos(φ) cos(θ) – r sin(φ) sin(θ)
y' = r sin(φ) cos(θ) + r cos(φ) sin(θ)
r
θ
φ Substitute…
x' = x cos(θ) – y sin(θ)
y' = x sin(θ) + y cos(θ)
11

2D Rotation
• This is easy to capture in matrix form:
• Although sin(θ) and cos(θ) are nonlinear functions of θ,
– x' is a linear combination of x and y
– y' is a linear combination of x and y
12

2x2 Matrices
13

2x2 Matrices
• What types of transformations can be
represented with a 2x2 matrix?
2D Identity?
2D Scale around (0,0)?
14

2x2 Matrices
• What types of transformations can be
represented with a 2x2 matrix?
2D Rotation around (0,0)?
2D Shear?
15

2x2 Matrices
• What types of transformations can be
represented with a 2x2 matrix?
2D Mirror (or reflect) about Y axis?
2D Mirror (or reflect) over (0,0)?
16

2x2 Matrices
• What types of transformations can be
represented with a 2x2 matrix?
2D Translation?
x'= x + t
x
NO!
y'= y + t
y
Only linear 2D transformations
can be represented with a 2x2 matrix
17

Linear Transformations
with 2x2 Matrices
• Linear transformations are combinations of …

– Scale,
|     |     |     |     | éx'ù |     | éa  | bùéxù |     |
| --- | --- | --- | --- | ---- | --- | --- | ----- | --- |

– Rotation,
=
|     |     |     |     | ê   | ú   | ê   | úê  | ú   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

| – Shear, and |     |     |     | y'  |     | c   | d   | y   |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
|              |     |     |     | ë   | û   | ë   | ûë  | û   |

– Mirror
• Properties of linear transformations:
| – Origin maps to origin |     |     |     |     |     |     |     |     |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- |

– Lines map to lines

– Parallel lines remain parallel
– Ratios are preserved (relative positions of points on a

straight line)
– Closed under multiplication (always produces 2x2’s):
|     | éx'ù | éa  | bùée |     | f   | i   | jùéxù |     |
| --- | ---- | --- | ---- | --- | --- | --- | ----- | --- |
ùé
=
|     | ê ú | ê   | úê  |     |     | úê  | úê  | ú   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | y'  | c   | d   | g   | h   | k   | l   | y   |
|     | ë û | ë   | ûë  |     |     | ûë  | ûë  | û   |
18

Homogeneous Coordinates
• How can we represent translation as a 3x3 matrix?
x'= x + t
x
y'= y + t
y
Answer:
éxù
Homogeneous coordinates
éxù
ê ú
homogeneous coords
¾¾¾¾¾¾® y
represent coordinates in 2 ê ú
ê ú
y
ë û
dimensions with a 3-vector.
ê1ú
ë û
19

Homogeneous Coordinates
• Add a 3rd coordinate to every 2D point
– (x, y, w) represents a point at location (x/w, y/w)
– (x, y, 0) represents a point at infinity
– (0, 0, 0) is not allowed
y
2
(2,1,1) or (4,2,2) or (6,3,3)
1
Convenient x
1 2
coordinate system
to represent many
useful transformations
20

Homogeneous Coordinates
• How can we represent translation as a 3x3 matrix?
| x'= | x + | t   |     |
| --- | --- | --- | --- |
x
| y'= | y + | t   |     |
| --- | --- | --- | --- |
y
Answer: Using the rightmost column:
|     | é1  | 0 t | ù   |
| --- | --- | --- | --- |
x
|             | ê   |     | ú   |
| ----------- | --- | --- | --- |
| Translation | = 0 | 1 t |     |
|             | ê   |     | ú   |
y
|     | ê   |     | ú   |
| --- | --- | --- | --- |
|     | 0   | 0   | 1   |
|     | ë   |     | û   |
21

2D Translation
| éx'ù | é1 0 | t ù éxù | éx  | + t |
| ---- | ---- | ------- | --- | --- |
ù
|      |       | x     |       | x   |
| ---- | ----- | ----- | ----- | --- |
| ê ú  | ê     | ú ê   | ú ê   | ú   |
| y'   | = 0 1 | t y   | = y   | + t |
|      | ê     | ú     |       |     |
| ê ú  |       | y ê   | ú ê   | y ú |
|      | ê     | ú     |       |     |
| ê1 ú | 0 0   | 1 ê1ú | ê     | 1 ú |
| ë û  |       | ë     | û ë   | û   |
|      | ë     | û     |       |     |
|      |       | t     |  = 2  |     |
x
|     |     | t   |  = 1 |     |
| --- | --- | --- | ---- | --- |
y
22

Basic 2D Transformations
• We can represent 2D transformations as 3x3
matrices in homogeneous coordinates
Translation Scale
Rotation Shear
23

Matrix Composition
• Transformations can be combined by
matrix multiplication
| éx'ù | æ é1 | 0   | t ùécosQ |     | - sin | Q   | 0ùés  | 0   | 0ùöé | xù  |
| ---- | ---- | --- | -------- | --- | ----- | --- | ----- | --- | ---- | --- |
|      |      |     | x        |     |       |     | x     |     |      |     |
|      | ç    |     |          |     |       |     |       |     | ÷    |     |
| ê ú  | ê    |     | úê       |     |       |     | úê    |     | ú    | ê ú |
| y'   | = 0  | 1   | t sin    | Q   | cosQ  |     | 0 0   | s   | 0    | y   |
|      | ç    |     |          |     |       |     |       |     | ÷    |     |
| ê ú  | ê    |     | y úê     |     |       |     | úê    | y   | ú    | ê ú |
|      | ç    |     |          |     |       |     |       |     | ÷    |     |
| êwú  | ê0   | 0   | 1 úê     | 0   | 0     |     | 1úê 0 | 0   | 1ú   | êwú |
| ë û  | è ë  |     | ûë       |     |       |     | ûë    |     | ûøë  | û   |
p'   =      T(t ,t )                R(Θ)                 S(s ,s )        p
|     |     | x   | y   |     |     |     |     | x y |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
24

Numerical Example: Rotation
Counterclockwise rotation by 90°:
|     |     | écos90   | -     | sin | 90  | 0ù  |     | é0  | -1  | 0ù  |     |
| --- | --- | -------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | ê        |       |     |     |     | ú   | ê   |     | ú   |     |
|     | R   | = sin 90 | cos90 |     |     | 0   | =   | 1   | 0   | 0   |     |
|     |     | ê        |       |     |     |     | ú   | ê   |     | ú   |     |
|     |     | ê 0      |       | 0   |     | 1ú  |     | ê0  | 0   | 1ú  |     |
|     |     | ë        |       |     |     |     | û   | ë   |     | û   |     |
Let our point p in homogeneous coor. be [4,-3,1]T, then:
y
p'
|     |      | é0 -1 | 0ù  | é   | 4   | ù   | é3ù |     |     |     |     |
| --- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |      | ê     |     | ú ê |     | ú   | ê   | ú   |     |     |     |
| p'= | R ×p | = 1 0 | 0   | ×   | - 3 | =   | 4   |     |     |     |     |
|     |      | ê     |     | ú ê |     | ú   | ê   | ú   |     |     | θ   |
x
|     |     | ê0 0 | 1ú  | ê   | 1   | ú   | ê1ú |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | ë    |     | û ë |     | û   | ë   | û   |     |     |     |
p
25

Numerical Example: Translation
A point is translated by t:
p' = p + t
| Let our point p be [4,-3,1]T, and t = [t |     |     |     |     |     | ,t ]T = [3,6]T |     |     |     |
| ---------------------------------------- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- |
x y
|     | é1  | 0   | t ùéxù | é1 0 | 3ù é | 4 ù é7ù |     |     |     |
| --- | --- | --- | ------ | ---- | ---- | ------- | --- | --- | --- |
x
|         | ê   |     | úê ú | ê     | ú ê    | ú ê | ú   |     |     |
| ------- | --- | --- | ---- | ----- | ------ | --- | --- | --- | --- |
| p'= T×p | = 0 | 1   | t y  | = 0 1 | 6 × -3 | =   | 3   |     |     |
|         | ê   |     | úê ú | ê     | ú ê    | ú ê | ú   |     |     |
y
|     | ê0  | 0   | 1 úê1ú | ê0 0 | 1ú ê | 1 ú ê1ú |     |     |     |
| --- | --- | --- | ------ | ---- | ---- | ------- | --- | --- | --- |
|     | ë   |     | ûë û   | ë    | û ë  | û ë     | û   | y   | p'  |
t
x
p
26

Numerical Example: R + T
Rotation and translation can be combined.
Let p=[4,-3,1]T, and t=[3,6]T and consider a 90°rotation:
|         |     |     | é1  | 0   | 3ù  | é0  | -1  | 0ù  |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|         |     |     | ê   |     | ú   | ê   |     | ú   |     |     |
| p'= T×R | ×p  | =   | 0   | 1   | 6   | × 1 | 0   | 0 = |     |     |
|         |     |     | ê   |     | ú   | ê   |     | ú   |     |     |
p'
|     |     |     | ê0  | 0   | 1ú  | ê0  | 0   | 1ú  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | ë   |     | û   | ë   |     | û   |     |     |
y
| é0  | -1  | 3ù  | é   | 4 ù | é    | 6 ù |     |     | t   |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
| ê   |     |     | ú ê | ú   | ê    | ú   |     |     |     |     |
| = 1 | 0   | 6   | × - | 3   | = 10 |     |     |     |     |     |
| ê   |     |     | ú ê | ú   | ê    | ú   |     |     |     |     |
| ê0  |     | 1ú  | ê   | ú   | ê    | ú   |     |     |     | x   |
|     | 0   |     |     | 1   |      | 1   |     |     | R   |     |
| ë   |     |     | û ë | û   | ë    | û   |     |     |     |     |
p
| Also, p' = [R | t] |     |     |     | ·p  |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2x3
27

Affine Transformations
• Affine transformations are combinations of

– Linear transformations, and
|     | éx'ù | éa b | c ùé xù |
| --- | ---- | ---- | ------- |

| – Translations                           | êy'ú | = êd e | f úê yú |
| ---------------------------------------- | ---- | ------ | ------- |
| • Properties of affine transformations:  | ê ú  | ê      | úê ú    |
|                                          | w    | 0 0    | 1 w     |
|                                          | ë û  | ë      | ûë û    |
– Origin does not necessarily map to origin

– Lines map to lines

– Parallel lines remain parallel
– Ratios are preserved (relative positions of

points on a straight line)
– Closed under multiplication
28

Projective Transformations
| • Projective transformations:  |     |     | é x'ù | éa b   | c ùé xù |
| ------------------------------ | --- | --- | ----- | ------ | ------- |
|                                |     |     | ê y'ú | = êd e | f úê yú |
– Affine transformations, and
|                    |     |     | ê ú | ê   | úê ú |
| ------------------ | --- | --- | --- | --- | ---- |
|                    |     |     | w'  | g h | i w  |
| – Projective warps |     |     | ë û | ë   | ûë û |
• Properties of projective transformations:

– Origin does not necessarily map to origin

– Lines map to lines

– Parallel lines do not necessarily remain parallel
– Angles are not preserved

– Ratios are not preserved
– Closed under multiplication
29

2D Transformations
An example to visualize the concept:
Original Image: A square is imaged as a square. Lines which are parallel
or perpendicular in real world have the same orientation in the image.
a) Affine: Orthogonal world lines are not imaged as orthogonal lines,
parallel world lines are parallel in the image.
b) Projective: Parallel world lines are imaged as lines converging as
getting far away from the camera.
Figure source: Hartley and Zisserman, Multiple View Geometry, 2nd Ed., 2004. 30

Recovering Transformations
?
T(x,y)
y y’
x x’
• Assume we are given input and output images and
we want to recover the transformation T ?
• If we let the user provide point correspondences,
how many do we need (next slide)?
Figure source: Hartley and Zisserman, Multiple View Geometry, 2nd Ed., 2004. 31

Translation: # correspondences?
?
T(x,y)
y y’
x x’
• How many Degrees of Freedom?
• How many correspondences needed for translation?
• What is the transformation matrix?
|     |     |     | é1 0 | t ù |
| --- | --- | --- | ---- | --- |
x
|                                         |     |     | ê     | ú   |
| --------------------------------------- | --- | --- | ----- | --- |
| One correspondence gives 2 equations, M |     |     | = 0 1 | t   |
|                                         |     |     | ê     | ú   |
y
1 for t , 1 for t
|     |     |     | ê0 0 | 1 ú |
| --- | --- | --- | ---- | --- |
|     | x   | y   | ë    | û   |
32

Affine: # correspondences?
?
T(x,y)
y y’
x x’
• How many DOF?
• How many correspondences needed for affine
transformation?
33

Projective: # correspondences?
?
T(x,y)
y y’
x x’
• How many DOF?
• How many correspondences needed for projective
transformation?
34

2D Projective Transformation
Example
The image in (a) is related to image in (b) via a 2D projective
transformation (8DOF), also called a homography. Four marked
point correspondences are used to determine this homography.
Then, the obtained homography is applied to the whole image
(with interpolation of course).
Source: Hartley and Zisserman, Multiple View Geometry, 2nd Ed., 2004. 35

Computing Homography
Assume we have four matched
|     |     | éh  | h   | h ù |
| --- | --- | --- | --- | --- |
|     |     | 1   | 2   | 3   |
points between images, how
|                            |     | ê   |     | ú   |
| -------------------------- | --- | --- | --- | --- |
|                            | H = | h   | h   | h   |
| do we compute projective   |     | ê 4 | 5   | 6 ú |
|                            |     | êh  | h   | h ú |
transformation (homography) H?
|     |     | ë   |     | û   |
| --- | --- | --- | --- | --- |
|     |     | 7   | 8   | 9   |
Hint: One correspondence gives 2 equations
Answer: Direct Linear Transform (DLT)
36

Computing Homography
Direct Linear Transform:
| é-  | u   | -   | v   | -1  |     | 0   |     | 0   | 0   | u u¢ |     | v u¢ | u¢  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- | --- | --- |
ù
|     | 1   |     | 1   |     |     |     |     |     |     | 1   | 1   | 1 1 | 1   |          |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
| ê   |     |     |     |     |     |     |     |     |     |     |     |     | ú   |          |     |
|     |     |     |     |     |     |     |     |     |     | v¢  |     | v¢  | v¢  |          |     |
|     | 0   |     | 0   | 0   |     | - u |     | - v | -1  | u   |     | v   |     |          |     |
| ê   |     |     |     |     |     |     |     |     |     |     |     |     | ú   |          |     |
|     |     |     |     |     |     |     | 1   | 1   |     | 1   | 1   | 1 1 | 1 h | = 0 Þ Ah | = 0 |
| ê   |     |     |     |     |     |     |     |     |     |     |     |     | ú   |          |     |

| ê   |     |     |     |     |     |     |     |     |     |      |     |      | ú   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- | --- | --- |
|     | 0   |     | 0   | 0   |     | - u |     | - v | -1  | u v¢ |     | v v¢ | v¢  |     |     |
| ë   |     |     |     |     |     |     |     |     |     |      |     |      | û   |     |     |
|     |     |     |     |     |     |     | n   | n   |     | n    | n   | n n  | n   |     |     |
• Apply SVD:  USVT = A
|     | h = V |     |     |     |  (column of V corr. to smallest singular value)  |     |     |     |     |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | ------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
•
smallest
|     |     |     |     |     |  (that is the last column of V, or last row of VT) |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | éh  | ù   |     |                                                    |     |     |     |     |     |     |     |     |     |     |
1
|     |     |     |     |     | éh  | h   | h   | ù   |     |     | In Python:  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     | ê   | ú   |     |     |     |     |     |     |     |             |     |     |     |     |
|     |     |     |     |     | 1   | 2   |     | 3   |     |     |             |     |     |     |     |
h
|     |     |      |     |     | ê   |     |     | ú   |     |     |     |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | h = | ê 2ú | H   | =   | h   | h   | h   |     |     |     |     |     |     |     |     |
U, S, Vh = np.linalg.svd(A)
|     |     | ê   | ú   |     | ê 4 | 5   |     | 6ú  |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|     |     |     |     |     | êh  | h   | h   | ú   |     |     | H = Vh[-1].reshape((3,3)) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------------- | --- | --- | --- | --- |
|     |     | ê   | ú   |     | ë   |     |     | û   |     |     |                           |     |     |     |     |
|     |     | h   |     |     | 7   | 8   |     | 9   |     |     |                           |     |     |     |     |
|     |     | ë   | û   |     |     |     |     |     |     |     |                           |     |     |     |     |
9
37

How to use computed H?
Computed homography is applied to the whole image.
Note: Homography works for 2D scenes, floor, painting, wall etc.
38

How to use computed H?
Computed homography is applied to the whole image.
Note: Homography works for 2D scenes, floor, painting, wall etc.
39

Interpolation for Image Warping
• Let x denote a 2D point (x,y)
• Given a coordinate transform x' = h(x) and a
source image f(x), how do we compute a
transformed image g(x')?
h(x)
f(x) g(x')
Slide source: Richard Szeliski
40

Forward Mapping
• Send each pixel f(x) to its corresponding location
x' = h(x) in g(x')
• What if the pixel lands “between” two pixels?
h(x)
f(x) g(x')
Slide source: Richard Szeliski
41

Forward Mapping
• Send each pixel f(x) to its corresponding location
x' = h(x) in g(x')
• What if the pixel lands “between” two pixels?
1) Use it for the nearest pixel
2) Add ‘contribution’ to several pixels, normalize later
Note: there will be gaps in the output image.
h(x)
f(x) g(x')
Slide source: Richard Szeliski
42

Backward Mapping
• Get each pixel g(x') from its corresponding
location x = h-1(x') in f(x)
• What if pixel comes from “between” two pixels?
h(x)
f(x) g(x')
Slide source: Richard Szeliski
43

Backward Mapping
• Get each pixel g(x') from its corresponding
location x = h-1(x') in f(x)
• What if pixel comes from “between” two pixels?
f(x) g(x')
Slide source: Richard Szeliski
44

Backward Mapping
• Get each pixel g(x') from its corresponding
location x = h-1(x') in f(x)
• What if pixel comes from “between” two pixels?
• Backward mapping: resample color value by
interpolating the source image pixels
y
x
f(x) g(x')
Slide source: Richard Szeliski
45

Interpolation
• Popular interpolation methods:
– nearest neighbor
– bilinear interpolation
– bicubic interpolation
46

Nearest Neigbour with
Backward Mapping
g(x', y') is equalized to the nearest pixel to f(x,y)
Input image (f)
x
Output image (g)
x’
y
y’
47

Bilinear Interpolation with
Backward Mapping
Itop = f(x ,y ) + [ f(x ,y ) − f(x ,y )]Δx Ibottom = f(x ,y ) + [ f(x ,y ) − f(x ,y )]Δx
|            | 0      | 0 1 0      | 0 0       |     |     |     |
| ---------- | ------ | ---------- | --------- | --- | --- | --- |
|            |        |            |           | 0 1 | 1 1 | 0 1 |
| g(x′, y′)  | = Itop | + [Ibottom | − Itop]Δy |     |     |     |
g(x', y')  =   f (x0,y0) + [ f(x1, y0) – f(x0, y0)]* Δx
|     |     |       + [ f(x0, y1) – f(x0, y0)]* Δy  |     |     |     |     |
| --- | --- | ------------------------------------- | --- | --- | --- | --- |
          + [ f(x1, y1) + f(x0,y0) – f(x0, y1) – f(x1, y0)] * Δx * Δy
Input	image	(f)
|     |     | x0 x1 |     |     |     |     |
| --- | --- | ----- | --- | --- | --- | --- |
Output	image	(g)
Δx
Δy
x’
y0
y1
y’
48

Bilinear Interpolation with
Backward Mapping
49

Bicubic Interpolation with
Backward Mapping
Uses 4x4 neighbourhood
Δx
(x0,y0)
Δy
(x,y)
50