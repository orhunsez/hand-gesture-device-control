CENG 391
Introduction to Image
Understanding:
Recitation-II

Feature Descriptors
Q1
SIFT describes the area around a keypoint.
It represents the local neighborhood of a
keypoint using the magnitude and
orientation of image gradients.
Gradient directions in a simplified patch
• What is the dimensionality of a standard SIFT descriptor? Explain how this
dimension is calculated.
• Why might the corner of a window be easier to match than a blank wall?
1

Feature Descriptors
Q2
Two views of the same fountain
Feature matching pairs keypoints across two images by linking those with
the most similar descriptors, with similarity measured by descriptor
distance. Each arrow links two patches.
▪ Which arrows link the same feature in both views? Explain.
▪ Accept all three pairs. Label each as a true or false positive.
▪ Keep distances of 100 or less. How many true and false positives remain?
2

Object Detection
Q3
| Cell | G₁  | G₂  |
| ---- | --- | --- |
A 2 × 2 HOG block has two nonzero
| A   | (10°, 2) | (30°, 1) |
| --- | -------- | -------- |
gradients per cell. Use nine bins of 180°.
| B   | (10°, 2) | (90°, 3) |
| --- | -------- | -------- |
Add each magnitude to its angle’s bin.
| C           | (10°, 2)  | (10°, 1) |
| ----------- | --------- | -------- |
| D (150°, 1) | (170°, 2) |          |
▪ Which bins receive votes in cells A and C? Give
Each pair gives (angle, magnitude)
each total.
▪ Write the nine entries of each histogram H₁, H₂,
H₃ and H₄ for cells A, B, C and D, respectively.
▪ Concatenate the histograms in order from A to
D. Write the block vector before normalization
and state its dimension.
3

Neural Networks
Q4
| Two neurons receive the same input:  | Term | A   | B   |
| ------------------------------------ | ---- | --- | --- |

|     |     | 1   | 2   |
| --- | --- | --- | --- |
Θ₁
 x = [ 2, −1, 3]
|     | Θ₂  | 1   | −1  |
| --- | --- | --- | --- |

|     | Θ₃  | 1   | −2  |
| --- | --- | --- | --- |
Each neuron adds its bias to the weighted
sum of the inputs. ReLU keeps positive
|     | Bias | −5  | 4   |
| --- | ---- | --- | --- |
values and sets negative values to zero.
Weights and bias for each neuron
▪ Calculate the weighted sum for each neuron before adding the bias.
▪ Add each bias and apply ReLU. Which neuron has a positive output?
4

Deep Learning and Object Classification
Q5
|     | Class | Score |
| --- | ----- | ----- |
A classifier scores a photo of a bus. For each
score zᵢ, use softmax.
|     | Car | z₁ = ln 6 |
| --- | --- | --------- |
Pᵢ = exp(zᵢ) / S
| where S is the summation of the scores.  | Bus  | z₂ = ln 3 |
| ---------------------------------------- | ---- | --------- |
|                                          | Bike | z₃ = 0    |
Scores before softmax
▪ Find the scores (exponential) of each score. What is their sum?
▪ Calculate the softmax probability of each class as a percentage. Check that the
three probabilities add up to 100%.
▪ Which class does the model predict? Is the prediction correct?
5

Deep Learning and Object Detection
Q6
Perform a two-dimensional max pooling
| operation on the given input matrix using  | 1 5 | 2 0 |
| ------------------------------------------ | --- | --- |
a 2 × 2 sliding window. Slide the window
|     | 4 3 | 8 6 |
| --- | --- | --- |
with stride = 1, selecting the maximum
value. Do not add any extra border
|     | 0 7 | 1 9 |
| --- | --- | --- |
elements around the edges of the input
grid (no padding), and provide the
|     | 2 6 | 5 4 |
| --- | --- | --- |
resulting output matrix.
Input feature map
▪ What are the output dimensions? How many windows are there?
▪ Write the full output grid.
▪ Replace the 8 in row 2, column 3 with a 2. Which output entries change? Give
their new values. Does every window that contained the 8 get a new maximum?
Explain.
6

Deep Learning and Object Detection
Q7
A YOLO object detector divides an image
into a 7 × 7 grid. Each cell proposes three
possible boxes. Some boxes may cover
the same object.
Grid cells and candidate boxes
▪ How many cells are in the grid?
▪ How many boxes can the whole grid propose?
▪ How might the detector report only two objects in the end?
7

Segmentation
Q8
Apply Otsu’s method such that pixels with level ≤ T
form class 1. The rest form class 2. For each class,
Level Count
use its pixel count n and mean μ.
w = n/8, 1 2
σ² = Σ(x − μ)² / n
3 2
Within-class variance:
5 2
7 2
Histogram of eight pixels
▪ For T = 3, find the weight, mean and variance of each class.
▪ Find the within-class variance.
▪ How does Otsu’s method select a threshold (T) value?
8

Segmentation
Q9
|     | 10 11 | 12 13 |
| --- | ----- | ----- |
Divide the grid into four 2 × 2 squares. Two
|     | 11 12 | 13 14 |
| --- | ----- | ----- |
neighboring squares can merge if the
| largest and smallest values in the  | 70 72 | 88 89 |
| ----------------------------------- | ----- | ----- |
combined region differ by at most 5.
|     | 71 73 | 90 91 |
| --- | ----- | ----- |
A 4 × 4 image
▪ Find the smallest and largest values in the top half.
▪ Can the two top squares merge? Show the difference.
▪ Can the two bottom squares merge? Explain using the same rule.
9

Morphological Operations
Q10
0 1 0
Place a cross over the center of the grid. It
covers the center and its four direct
1 1 1
neighbors. A hit needs one or more
foreground pixels. A fit needs every
0 1 0
covered pixel to be 1.
Binary neighborhood
▪ How many foreground pixels does the cross cover?
▪ Does the cross hit? Does it fit?
▪ Replace the cross with a solid 3 × 3 square. Does it hit? Does it fit?
10

Morphological Operations
Q11
The picture shows a filled shape and its
outline. For a smaller example, imagine a
solid 5 × 5 square. Erosion removes a one-
pixel layer from every side.
A silhouette and its inner boundary
▪ How many pixels does the original square contain?
▪ How wide and how tall is the smaller square after erosion?
▪ Subtract the smaller square’s area from the original area. How many pixels form
the outline?
11

2D Transformations and Image Warping
Q12
Apply the transformation matrix for the
2 0 2
point (0, 0) origin with homogeneous
coordinates as w=1.
0 1 2
0.5 0 1
Transformation matrix
▪ What are the new x- and y-coordinates of the origin?
▪ What types of operations are performed with this transformation matrix?
12

2D Transformations and Image Warping
Q13
Enlarge an image by a factor of 2 about the
origin.
Considering forward and backward mapping:
Backward lookup from output to input
▪ Where does the input pixel (2, 3) land?
▪ Which input position supplies the output pixel (8, 4)?
▪ Output (5, 4) maps back to (2.5, 2). Do we need to apply an interpolation?
13