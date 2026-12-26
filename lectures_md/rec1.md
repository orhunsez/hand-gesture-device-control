CENG 391
Introduction to Image
Understanding:

Recitation-I

Camera Components

A 50 mm lens is used to photograph an object
with a blurred background. The pupil diameter
can be set to 12.5 mm or 6.25 mm.

Calculate the f-number for D = 12.5 mm and
D = 6.25 mm.

Find D when a 50 mm lens is set to f/2.5.

Which of the options provides a shallower depth of field?

2

Image Resolution

An uncompressed 1,024 × 768 single-
channel image is stored either as 2-bit
or 8-bit grayscale.

State the number of available gray levels for
each bit depth.

Calculate storage in bits for both images.

Explain how halving both the width and height affects the
image's spatial resolution and intensity resolution.

3

Image Resolution

A print shop scans a 6 inches × 4 inches
photograph. The first scan uses 300 DPI.
A higher-detail version will use 600 DPI.
Assume square pixels and no resizing.

Compute image width, height and pixel count
at 300 DPI.

Repeat at 600 DPI, by what factor does pixel
count grow?

Does a DPI change alone increase grayscale bit depth?

4

Intensity Transformation

Five grayscale pixels have intensities:

        [0, 16, 64, 144, 255]

Use the power law transformation:
 s = r^γ with γ = 0.5 and γ = 2.0.

Calculate the transformed intensities (round
to nearest integer).

How the value of γ effects the image?

5

Intensity Transformation

An old X-ray uses only gray levels 100 to 150. A
linear contrast stretching operation maps this range
to 0 to 255, assume values outside this input range
are clamped.

Write the transformation g(f) within [100,150].

Compute the new gray levels for inputs 100, 120 and
150.

Draw the mapping graph.

6

A company scans old printed documents.
Dust produces random black or white
dots, the text is also slightly blurred. Text
stroke width must be preserved for OCR.

Name the noise model and choose an initial
filter.

Propose a second filter to improve legibility.

Explain how the kernel size of the initial filter
affects noise removal and text readability.

Spatial Filtering

7

A square grayscale image has dimensions
7 × 7 pixels. A spatial filter of size f × f is
applied to the image.

A 3 × 3 filter is applied with 1 pixel of zero-padding
on each side and a stride of 2 pixels. Calculate the
output image dimensions.

A 3 × 3 filter is applied without padding and with a
stride of 1 pixel. Calculate the output image
dimensions.

Spatial Filtering

8

Edge Detection

An image processing system analyzes a grayscale
image to detect object boundaries.
The 3 × 3 intensity patch is extracted from a
region where pixel intensities change in both the
horizontal and vertical directions.
Apply the 3 × 3 Sobel operator to the center pixel
and answer the following questions.

0

1

2

1

2

3

2

3

4

Compute the rates of intensity change with respect
to the x and y directions, denoted by gx and gy.

Compute the gradient magnitude                 .

Determine the edge direction with arctan (inverse
tangent).

9

Frequency Domain

A 256 × 256 image is transformed with a
2-D DFT and the zero-frequency
component is shifted to the middle of the
display. A candidate coefficient is shown at
(u, v) = (158, 168).

Where is the DC coefficient in the shifted image?

Find D(u,v) value to determine the distance.

Construct an ideal Low-Pass Filter with
D₀ = 40 pass this coefficient?

10

Frequency Domain

An industrial inspection photo shows
repeating vertical brightness stripes caused
by electronic interference. In the shifted
Fourier magnitude, bright symmetric peaks
appear on the horizontal frequency axis.

Why do isolated symmetric spectral peaks
appear?

What frequency-domain filtering family is
taught for periodic noise?

11

Three edge pixels are A = (1,1), B = (3,3),
C = (5,5). They lie on the same straight
line. Use the Hough form:

x cos θ + y sin θ = ρ

Determine the line equation in xy space.

Give one valid (ρ, θ) pair, with θ in [0°, 180°).

How many votes do these points contribute to
that accumulator cell?

Line Detection

12

Interest Point Matching

An interest-point patch A in the first image
has two candidate matches B and C in the
second image. Compare aligned 2 × 2
pixel values using

SSD = Σ(Aᵢ − candidateᵢ)²

Compute SSD(A,B) over all four pixel
positions.

Compute SSD(A,C) over all four pixel
positions.

Which candidate matches best, and why can
brightness shifts mislead SSD?

13

