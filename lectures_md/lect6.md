CENG 391
Introduction to Image
Understanding:
Filtering in Frequency Domain

Contents
In this lecture we will look at image enhancement in the
frequency domain
– Jean Baptiste Joseph Fourier
– The Fourier series & the Fourier transform
– Image Processing in the frequency domain
• Image smoothing
• Image sharpening
• Noise removal
– Fast Fourier Transform
2

Jean Baptiste Joseph Fourier
Fourier was born in France in 1768
– Most famous for his work “La Théorie
Analitique de la Chaleur” published in
1822
– Translated into English in 1878: “The
Analytic Theory of Heat”
Nobody paid much attention when the work was first
published
It turned out to be one of the most important
mathematical theories in modern engineering
3

The Big Idea
=
Any function that periodically repeats itself can be
expressed as a sum of sines and cosines of different
frequencies each multiplied by a different coefficient –
called a Fourier series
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

The Big Idea (cont…)
The above
function is
composed of the
four sine and
cosine functions
given below.
5

The Big Idea (cont…)
Another example
=
+
=
6

The Big Idea (cont…)
…
=
+
=
7

The Big Idea (cont…)
…
=
+
=
8

The Big Idea (cont…)
…
=
+
=
9

The Big Idea (cont…)
…
=
+
=
10

Visual Explanation (cont…)
11

The Discrete Fourier Transform (DFT)
|                                    |     |       |      |                              |      |        | f(x) |        | x   |             |     |
| ---------------------------------- | --- | ----- | ---- | ---------------------------- | ---- | ------ | ---- | ------ | --- | ----------- | --- |
| The Discrete Fourier Transform of  |     |       |      |                              |      |        |      | , for  |     |  = 0, 1, 2… |     |
| M-1 denoted by                     |     |       | F(u) | , is given by the equation:  |      |        |      |        |     |             |     |
|                                    |     |       |      | 1                            | M -1 |        |      |        |     |             |     |
|                                    |     |       |      |                              | å    |        | -    | j2pux/ | M   |             |     |
|                                    |     | F (u) | =    |                              |      | f (x)e |      |        |     |             |     |
M
x=0
| for  u  = 0,1,2.. M-1. This is related to sines and cosines  |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
jq
| with the Euler’s formula: |     |      |     |     | e   | = cosq+ |     | j sinq |     |     |     |
| ------------------------- | --- | ---- | --- | --- | --- | ------- | --- | ------ | --- | --- | --- |
|                           | 1   | M -1 |     |     |     |         |     |        |     |     |     |
[ ]
å
| F (u) | =   |     | f (x) | cos | 2pux |     | / M | - j | sin | 2pux | / M |
| ----- | --- | --- | ----- | --- | ---- | --- | --- | --- | --- | ---- | --- |
M
x=0
12

The Discrete Fourier Transform (DFT)
• Example : F(u) = sin(2πf u) + (1/3)sin(2π(3f) u)
=
+
13

The Discrete Fourier Transform in 2D
The Discrete Fourier Transform of  f(x,y) , for  x  = 0, 1, 2…
|          |     | y                         |     |     |     | F(u,v) |                |     |     |
| -------- | --- | ------------------------- | --- | --- | --- | ------ | -------------- | --- | --- |
| M-1 and  |     |  = 0,1,2…N-1, denoted by  |     |     |     |        | , is given by  |     |     |
the equation:
M -1N -1
å å
|     | F   | (u, v) = |     | f (x, | y)e | - j2p(ux/ | M +vy | / N ) |     |
| --- | --- | -------- | --- | ----- | --- | --------- | ----- | ----- | --- |
x=0 y=0
|                                      | u                 |                                            | v             |                               |     |                       |            |        |     |
| ------------------------------------ | ----------------- | ------------------------------------------ | ------------- | ----------------------------- | --- | --------------------- | ---------- | ------ | --- |
| for                                  |  = 0,1,2…M-1 and  |                                            |  = 0,1,2…N-1  |                               |     | (MxN is image size).  |            |        |     |
| Each term of the Fourier Transform ( |                   |                                            |               |                               |     | F(u,v)                |  for each  |        |     |
|                                      |                   | u                                          |               |                               |     |                       |            | f(x,y) |     |
| value of                             |                   | ) is composed of the sum of all values of  |               |                               |     |                       |            |        | .   |
| The values of function               |                   |                                            | f(x,y)        | , in turn, are multiplied by  |     |                       |            |        |     |
sines and cosines of various frequencies.
14

DFT & Images
Intensity Image
Fourier Image
15
http://sharp.bu.edu/~slehar/fourier/fourier.html#filtering

DFT & Images
Signals
can be
added
+ =
http://sharp.bu.edu/~slehar/fourier/fourier.html#filtering
More: http://www.cs.unm.edu/~brayer/vision/fourier.html 16

DFT & Images
The DFT of a two dimensional image can be visualised
by showing the spectrum of the images component
frequencies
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
DFT

DFT & Images (cont…)
18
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
DFT
Scanning electron microscope Fourier spectrum of the image
image of a damaged integrated
circuit magnified ~2500 times

DFT & Images (cont…)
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

DFT & Images (cont…)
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

The Inverse DFT
It is really important to note that the Fourier transform is
completely reversible.
The inverse DFT is given by:
1 M -1N -1
å å j2p(ux/ M +vy / N )
f (x, y) = F (u, v)e
MN
u=0 v=0
for x = 0, 1, 2…M-1 and y = 0, 1, 2…N-1.
u and v (domain) are the frequency variables, x and y
(range) are the spatial variables.
21

The DFT and Image Processing
To filter an image in the frequency domain:
1. Compute the DFT, F(u,v), of the image
2. Multiply F(u,v) by a filter function H(u,v)
3. Compute the inverse DFT of the result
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

Some Basic Frequency Domain Filters:
Low-Pass and High-Pass Filters
Low frequencies in the Fourier Transform are
responsible for general gray level appearance.
High frequencies are responsible for details such as
edges, noise.
A filter that eliminates high frequencies while “passing”
low frequencies is called a low-pass filter.
A filter that does the opposite is called a high-pass filter.
23

Some Basic Frequency Domain Filters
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
Low Pass Filter
High Pass Filter

Smoothing Frequency Domain Filters
Smoothing is achieved in the frequency domain by
dropping out the high frequency components.
Therefore, smoothing filters are low-pass filters.
The basic model for filtering is:
G(u,v) = H(u,v)F(u,v)
where F(u,v) is the Fourier transform of the image and
H(u,v) is the filter transform function.
25

Low-pass Filter Example
Top row: Spatial smoothing with a Gaussian filter.
Bottom row: Smoothing in frequency domain (H(u,v) is a Gaussian).
High frequencies are eliminated, so it is a low-pass filter.
26

Ideal Low Pass Filter
Simply cut off all high frequency components that are a
specified distance D from the origin of the transform.
0
Changing the distance alters the behaviour of the filter.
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

Ideal Low Pass Filter (cont…)
The transfer function for the ideal low pass filter can be
given as:
|     |     | ì1  if D(u, |     | v)  | £   | D   |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | --- |
0
| H (u, | v)  | =   |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- |
í
|     |     | 0  if D(u, |     |     | v) > | D   |     |     |
| --- | --- | ---------- | --- | --- | ---- | --- | --- | --- |
î
0
where D(u,v) is given as:
|      |      |       |     |      | 2    |     |      | 2 1/2 |
| ---- | ---- | ----- | --- | ---- | ---- | --- | ---- | ----- |
| D(u, | v) = | [(u - | M   | / 2) | + (v | - N | / 2) | ]     |
28

Ideal Low Pass Filter (cont…)
An image of size 500x500 It’s Fourier spectrum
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
A series of ideal low pass filters of radius 5, 15, 30, 80
and 230 superimposed on the Fourier spectrum.

Ideal Low Pass Filter (cont…)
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

Ideal Low Pass Filter (cont…)
31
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

Ideal Low Pass Filter (cont…)
32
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
Result of filtering
with ideal low pass
Original
filter of radius 5
image
Result of filtering Result of filtering
with ideal low pass with ideal low pass
filter of radius 15 filter of radius 30
Result of filtering
Result of filtering
with ideal low pass
with ideal low pass
filter of radius 230
filter of radius 80

Ideal Low Pass Filter (cont…)
33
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
Result of filtering
with ideal low pass
filter of radius 5

Ideal Low Pass Filter (cont…)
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
Result of filtering
with ideal low pass
filter of radius 15

Butterworth Low-pass Filters
The transfer function of a Butterworth low-pass filter of order
n with cutoff frequency at distance D from the origin is
0
defined as:
35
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
1
H (u, v) =
2n
1+ [D(u, v) / D ]
0

Butterworth Low-pass Filter (cont…)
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
Result of filtering
with Butterworth filter
Original
of order 2 and cutoff
image
radius 5
Result of filtering with Result of filtering
Butterworth filter of with Butterworth
order 2 and cutoff filter of order 2 and
radius 15 cutoff radius 30
Result of filtering
Result of filtering with
with Butterworth
Butterworth filter of
filter of order 2 and
order 2 and cutoff
cutoff radius 230
radius 80

Butterworth Low-pass Filter (cont…)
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
Original
image
Result of filtering
with Butterworth filter
of order 2 and cutoff
radius 5

Butterworth Low-pass Filter (cont…)
38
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
Result of filtering
with Butterworth filter
of order 2 and cutoff
radius 15

Comparison between Butterworth and
Ideal Low-Pass Filters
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
Result of filtering with Result of filtering
Butterworth filter of order 2 with ideal low pass
and cutoff radius 15 filter of radius 15

Gaussian Low-pass Filters
The transfer function of a Gaussian low-pass filter is
defined as:
40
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
2 2
-D (u,v)/ 2D
H (u, v) = e
0

Gaussian Low-pass Filters (cont…)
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
Result of filtering
Original with Gaussian filter
image with cutoff radius 5
Result of filtering Result of filtering
with Gaussian with Gaussian filter
filter with cutoff with cutoff radius 30
radius 15
Result of filtering
Result of filtering
with Gaussian
with Gaussian filter
filter with cutoff
with cutoff radius
radius 80
230

Low-pass Filters Compared
Result of filtering
Result of filtering
with Butterworth
with ideal low pass
filter of order 2
filter of radius 15
and cutoff radius
15
Result of filtering
with Gaussian
filter with cutoff
radius 15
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

Low-pass Filtering Examples
E.g. Gaussian low-pass filter used to connect broken text
43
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

Low-pass Filtering Examples (cont…)
Different low-pass Gaussian filters used to remove
blemishes in a photograph
44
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

Sharpening in the Frequency Domain
Edges and fine detail in images are associated with
high frequency components
High-pass filters only pass the high frequencies,
eliminate the low ones
High-pass frequencies are precisely the reverse of low
pass filters, so:
|     | H (u, v) = 1 – H | (u, v) |
| --- | ---------------- | ------ |
|     | hp               | lp     |
45

Ideal High Pass Filters
The ideal high pass filter is given as:
where D is the cut off distance as before
0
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
ì0 if D(u, v) £ D
0
H (u, v) =
í
1 if D(u, v) > D
î
0

Ideal High Pass Filters (cont…)
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
Result of ideal high  Result of ideal high  Result of ideal high
pass filtering with  pass filtering with  pass filtering with
| D  = 15 | D  = 30 | D  = 80 |
| ------- | ------- | ------- |
47
| 0   | 0   | 0   |
| --- | --- | --- |

Butterworth High-Pass Filters
The Butterworth high pass filter is given as:
where n is the order and D is the cut off distance as before
0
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
1
H (u, v) =
2n
1+ [D / D(u, v)]
0

Butterworth High Pass Filters (cont…)
Result of Result of
Butterworth Butterworth
high pass high pass
filtering of filtering of
order 2 with order 2 with
D = 15 D = 80
0 0
Result of Butterworth high pass
filtering of order 2 with D = 30
0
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

Gaussian High Pass Filters
The Gaussian high pass filter is given as:
where D is the cut off distance as before
0
50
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
2 2
-D (u,v)/ 2D
H (u, v) = 1- e
0

Gaussian High Pass Filters (cont…)
Result of Result of
Gaussian Gaussian
high pass high pass
filtering with filtering with
D = 15 D = 80
0 0
Result of Gaussian high pass
filtering with D = 30
0
51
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

Highpass Filter Comparison
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
Result of ideal high  Result of Butterworth high  Result of Gaussian
pass filtering with  pass filtering of order 2  high pass filtering with
| D  = 15 | with D |  = 15 | D  = 15 | 52  |
| ------- | ------ | ----- | ------- | --- |
| 0       |        | 0     | 0       |     |

Highpass Filter Comparison
Result of ideal high
pass filtering with
D = 15
0
53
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

Highpass Filter Comparison
Result of Butterworth
high pass filtering of
order 2 with D = 15
0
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

Highpass Filter Comparison
Result of Gaussian
high pass filtering
with D = 15
0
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

High Frequency Emphasis Filter
It may be advantageous to emphasize
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
the high-frequency components of
an image, instead of eliminating the
low-frequency components.
| H   | (u, v) | = a + | b × H | (u, v) |
| --- | ------ | ----- | ----- | ------ |
| hfe |        |       | hp    |        |
Typical values for a is 0.25 to 0.5.
56

Highpass Filtering Example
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
ycneuqerf
hgiH
egami
lanigirO
tluser
sisahpme
Highpass
filtering
result
equalisation
After
histogram

Laplacian In The Frequency Domain
58
fo
TFD
esrevnI
eht
ni
naicalpaL
eht
ni
naicalpaL
niamod
ycneuqerf
niamod
ycneuqerf
domain
in
the
frequency
2-D
image
of
Laplacian
Zoomed section of
the image on the
left compared to
spatial filter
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

Laplacian In The Frequency Domain
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
Laplacian in the
| H (u, | v)  | = -(u | 2 + v 2 | )   |
| ----- | --- | ----- | ------- | --- |
frequency domain:
Enhanced image  2
| g(x, | y) = | f (x, | y) - Ñ | f   |
| ---- | ---- | ----- | ------ | --- |
in spatial domain:
Enhancing in
| G(u, | v)  | = 1- | H (u, v) |     |
| ---- | --- | ---- | -------- | --- |
frequency domain:
|      |      |     | 2 2    |     |
| ---- | ---- | --- | ------ | --- |
| G(u, | v) = | 1+  | (u + v | )   |
Attention: This is a sort of
high frequency emphasis filter
59

Frequency Domain Laplacian Example
Laplacian
Original
filtered
image
image
Laplacian
Enhanced
image scaled
image
60

Fast Fourier Transform
The reason that Fourier based techniques have
become so popular is the development of the Fast
Fourier Transform (FFT) algorithm
Allows the Fourier transform to be carried out in a
reasonable amount of time. Reduces the amount of
time required by a factor of 100 – 600 times!
Python function for 2-D FFT: np.fft.fft2()
61

Periodic Noise
Typically arises due to
electrical or electromagnetic
interference.
Gives rise to regular noise
patterns in an image.
Frequency domain techniques
in the Fourier domain are most
effective at removing periodic
noise.
62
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

Band Reject Filters
Removing periodic noise from an image involves
removing a particular range of frequencies from that
image.
Band reject filters can be used for this purpose
An ideal band reject filter is given as follows:
W
ì
|     |     | 1 if |  D(u, | v) < | D - |     |     |     |
| --- | --- | ---- | ----- | ---- | --- | --- | --- | --- |
ï
0
2
ï
|       |      | ï    |      | W   |        |      |     | W   |
| ----- | ---- | ---- | ---- | --- | ------ | ---- | --- | --- |
| H (u, | v) = | 0 if |  D - |     | £ D(u, | v) £ | D + |     |
í
|     |     |     | 0   |     |     |     | 0   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | 2   |     |     |     | 2   |
ï
W
ï
|     |     | 1 if |  D(u, | v) > | D + |     |     |     |
| --- | --- | ---- | ----- | ---- | --- | --- | --- | --- |
|     |     | ï    |       |      | 0   |     |     |     |
2
î
63

Band Reject Filters (cont…)
The ideal band reject filter is shown below, along
)2002( gnissecorP egamI latigiD ,sdooW & zelaznoG morf nekat segamI
with Butterworth and Gaussian versions of the filter.
| Ideal Band          | Butterworth  | Gaussian     |
| ------------------- | ------------ | ------------ |
| Reject Filter       | Band Reject  | Band Reject  |
| Filter (of order 1) |              | Filter       |
64

Band Reject Filter Example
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
Image corrupted by Fourier spectrum of
sinusoidal noise corrupted image
Butterworth band
Filtered image
reject filter

Frequency Domain Filtering &
Spatial Domain Filtering
Similar jobs can be done in the spatial and frequency
domains.
Filtering in the spatial domain can be easier to
understand.
Filtering in the frequency domain can be much faster –
especially for large images.
66

Summary
We examined image enhancement in frequency domain
– The Fourier series & the Fourier transform
– Image smoothing & sharpening in frequency domain
– Fast Fourier Transform
67