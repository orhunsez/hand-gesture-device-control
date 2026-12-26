CENG 391
Introduction to Image
Understanding:
Introduction

Lectures
Lecturer: Altuğ Yiğit
Teaching Assistants: Ceren Sözeri, Güliz Akkaya
Face-to-face: Friday, 13:30-16:15
Teams Code: zde9yf3
2

Course Information
Summary: This course covers the basic image processing
techniques and approaches for image content analysis.
The course content includes memory representation of
images, image formation and processing, feature
description, object detection, image segmentation, image
alignment, and camera geometry.
3

Course Information
Textbooks: Following books provide material for theoretical
concepts and python code for the topics we cover:
- Computer Vision: Algorithms and Applications by Richard
Szeliski, 2nd Ed., 2022. Download electronic version from http://
szeliski.org/Book/
- Computer Vision: A Modern Approach, Forsyth & Ponce,
Prentice Hall, 1st Ed. 2002, 2nd Ed. 2011.
- Digital Image Processing, Gonzales and Woods, 3rd Ed. 2008.
- Python for Computer Vision (free book)
ProgrammingComputerVision_CCdraft.pdf
4

Course Information
Grade distribution:
• Homework (10%)
• Project (20%)
• Midterm exam (30%)
• Final exam (40%)
Coding environment: We will be using Python with
necessary libraries: numpy, sklearn, opencv, pandas,
matplotlib, etc.
Coding examples in the class will be presented with Colab/
Jupyter notebooks.
Projects will be reported and presented one/two week before
the final exam (on January 8th and January 15th). Those will
be graded based on project, reports, and presentations.
5

Course Information
Required background:
- Linear Algebra
- Matrices, vectors and operations of these
- Eigenvalues and Eigenvectors
- Statistics
- Basic concepts (mean, variance, etc.)
- Distributions (Gaussian, normal, etc.)
- Python Programming
6

Course Outline
– Introduction
– Fundamentals
– Image enhancement
(Image filtering and histogram processing)
– Spatial and Frequency Filtering
– Line, edge, corner detection
– Feature description
– Object detection (with and without deep learning)
– Image segmentation
– Morphological processing
– Image warping
– Camera geometry
7

Learning Outcomes
• To be able to use the basic image processing algorithms
in problem solutions.
• To be able to list the basic image processing algorithms
and their properties.
• To be able to apply image analysis techniques to
industrial problems.
• To be able to compare different kinds
of image content analysis algorithms
for a given problem.
8

Cameras
Earliest one is a pinhole camera.
9

Cameras
Today’s cameras use the same principal but with complex
sensors and lenses.
The components of modern cameras:
Lens Aperture Shutter Sensor Image Processor
10

Lens
Lens - Types
Wide-angle Normal. Telephoto Zoom Fisheye
Focal
Length 14–35 mm 50 mm 70–300 mm Variable 8–16 mm
FOV
Degree ~64-114° ~46° ~8-34° Variable ~180°
11

Lens
Lens – Example Images
18mm 35mm 50mm 130mm 200mm
12

Lens
Lens - Radial Distortion
• Higher distortion for wide angle lenses.
• It is possible to calibrate the camera to estimate the
distortion parameters.
• Usually distortion is removed as a preprocessing stage.
13

Lens
14

Aperture
Aperture - Depth-of-Field
By KoeppiK, CC BY-SA 4.0
• Aperture is denoted by f-stops.
• A larger aperture literally means a wider opening than a narrow
aperture.
15

Aperture
Aperture – Example Images
f/5.6 f/16 f/32
• As well as exposure, aperture also affects depth of field: large
apertures create a shallow depth of field, meaning only a small area of
the scene is in sharp focus.
• As the aperture gets smaller, the depth of field grows, so that more of
the scene is in focus.
16

Shutter
17

Sensor – Photographic Film
• Plastic film coated with a gelatin emulsion.
• Contains tiny silver halide crystals that are light sensitive.
• Exposure to light converts the silver halide to metallic silver that blocks
light.
• Early forms used in early 1850s, achieved modern form in the late
1880s.
18

Sensor – Digital Era
• First developed during the 1980s and gradually replaced photographic
film.
• These sensors could capture light directly onto a grid of light-sensitive
elements (pixels), which could then be processed and stored digitally.
• Unlike photographic film, digital sensors allowed for instant image
review without the need for chemical development.
19

Sensor – Size And Aspect Ratio
• “35mm” is the size of a single image on photographic film.
20

Sensor – Global/Rolling Shutter
• Cheaper cameras read sensor pixel lines one after another at slightly
different times (Rolling shutter).
• High-end cameras real all sensor pixels at the same time (Global
shutter).
21

A/D Converter
• Sensors capture analog data.
• The data need to be quantized to be processed by digital
• circuits.
• An Analog-to-Digital (ADC) converter quantizes the analog
• signal usually into a 12-14 bits digital signal (RAW).
• Most current image representations like JPEG use an 8 bit representation
of this data.
22

Color Filter Arrays
• Bayer Pattern
23

Color Filter Arrays
• Demosaicking
24

What is a Digital Image?
A digital image is a representation of a two-
dimensional image as a finite set of digital values,
called picture elements (pixels)
25

What is a Digital Image? (cont…)
Pixel values typically may represent gray levels,
colors, heights, opacities etc.
Real world is continuous.
A digital image is a discrete approximation of a real
scene (this is called digitization).
1 pixel
26

What is a Digital Image? (cont…)
Common image formats include:
– 1 sample per point (B&W or Grayscale)
– 3 samples per point (Red, Green, and Blue)
– 4 samples per point (Red, Green, Blue, and “Alpha”,
a.k.a. Opacity)
For most of this course we will focus on gray-scale images.
27

What is a Digital Image? (cont…)
Digital image is
represented as a
function f(x,y).
It has a 2D domain
(coordinates) and 1D
range, which can
indicate a gray-value
or a color channel or
height or opacity, etc.
28

What is a Digital Image? (cont…)
An 8-bit image, intensity values are in [0,255].
Intensity profiles for selected two rows:
29

From Image Processing
to Image Understanding
The continuum from image processing to computer
vision/image understanding can be broken up into:
low-level, mid-level and high-level processes
| Low Level Process |     | Mid Level Process  |     | High Level Process        |     |
| ----------------- | --- | ------------------ | --- | ------------------------- | --- |
| Input: Image      |     | Input: Image       |     | Input: Attributes         |     |
|                   |     |                    |     |                           |     |
| Output: Image     |     | Output: Attributes |     | Output: Understanding     |     |
| Examples: Noise   |     | Examples: Corner/  |     | Examples: Scene           |     |
| removal, image    |     | edge detection,    |     | understanding,            |     |
| sharpening        |     | extracting shape   |     | Classification of objects |     |
attributes,segmentation
Computer vision, Image Understanding
30

From Low- to High-level Processing
An example: Machinery hardware recognition
|     | image  |     | contour  |     |     | which of them  |     |
| --- | ------ | --- | -------- | --- | --- | -------------- | --- |
segmentation
|              | sharpening |     | extraction |     |     | are bolts? |            |
| ------------ | ---------- | --- | ---------- | --- | --- | ---------- | ---------- |
| Low-level    |            |     |            |     |     |            | High-level |
31

History of Digital Images
1920s: First applications were in the news-
paper industry
– Pictures were coded for cable transfer,
transferred by submarine cable between
London and New York, and
Early digital image
reconstructed at the receiving end
1964: Computers used to
improve the quality of
images of the moon taken
by the Ranger 7 probe
32

History of Digital Images
1979: Sir Godfrey N.
Hounsfield & Prof. Allan M.
Cormack share the Nobel
Prize in medicine for the
invention of tomography.
Typical head slice CAT
image
33

History of Digital Images
Today: Use of digital images is everywhere
– Artistic effects
– Medicine
– Remote sensing
– Industrial inspection
– Law enforcement
– Autonomous vehicles
34

Why Study Image Understanding?
• Billions of images/videos captured per day
• Huge number of potential applications
35

Examples: Artistic Effects
Artistic effects are used
to make images more
visually appealing.
36

Examples: Medicine
Medical image processing to
find edges, areas of tissues.
37

Examples: Remote Sensing
Remote Sensing and GIS
– Terrain classification
– Meteorology
38

Examples: Industrial Inspection
Human operators are
expensive, slow and
unreliable.
Make machines do the
job instead.
Industrial vision systems
are used in all kinds of
industries.
Can we trust them?
39

Examples: Face detection
• Nearly all cameras detect faces in real time
– (Why?)
40

Examples: Law Enforcement / Security
– Number plate recognition for speed cameras and
automated toll systems
– OCR
41

Examples: Autonomous Vehicles
Object detection for
self-driving cars or
drones.
42

Some Key Concepts
Image Enhancement / Image Restoration
43

Some Key Concepts
Segmentation
44

Some Key Concepts
Morphological Processing
45

Some Key Concepts
Object Detection (Today mostly CNNs are used)
Gradient-based techniques
(not popular anymore)
46

Some Key Concepts
• Computing the 3D shape of the world
47

Some Key Concepts
Image Compression
Original data size
Data size is reduced to
half without any loss on
perception.
48

Some Key Concepts
Image Warping
?
49

Self-Study for Next Week
– Download and install Python, Jupyter on your
computer.
– See how you can read, display an image with its
information (image type, size, colored or not).
50