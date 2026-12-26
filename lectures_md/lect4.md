CENG 391
Introduction to Image
Understanding:
Image Enhancement
(Histogram Processing)

Image Histograms
The histogram of an image shows us the
distribution of gray levels in the image.
Massively useful in image processing, especially in
segmentation.
Gray Levels
2
seicneuqerF

Histogram Examples (cont…)
3

Histogram Examples (cont…)
4

Histogram Examples (cont…)
5

Histogram Examples (cont…)
6

Histogram Examples (cont…)
Note that the high contrast image has the most evenly spaced
histogram.
7

Brightness And Contrast
We can transform image pixel values linearly to
change the brightness of the image:
I(x, y) ← max(min(α × I(x, y) + c, 255), 0)
I(x, y) ← clamp(α × I(x, y) + c)
8

Brightness And Contrast
9

Brightness And Contrast
10

Contrast Stretching
We can fix images that have poor contrast by
applying a gray-level transformation function.
This is also called contrast stretching.
How do we decide on
this transformation
function?
11

Linear Stretching
Enhance the dynamic range by linear
stretching the original gray levels to
the range of 0 to 255.
| • [s , s | ] is the original gray level range.  |         |         |       |     |
| -------- | ------------------------------------ | ------- | ------- | ----- | --- |
| 1        | 2                                    |         |         |       |     |
| • [t , t | ] is the target gray level range.    |         |         |       |     |
| 1        | 2                                    |         |         |       |     |
|          | g(f) = (f – s                        | )/(s –s | )*(t –t | ) + t |     |
|          |                                      | 1 2     | 1 2     | 1     | 1   |
Example:
| • [s , s | ]=[100, 150]   and   [t |     | , t | ]=[0, 255]  |     |
| -------- | ----------------------- | --- | --- | ----------- | --- |
| 1        | 2                       |     | 1   | 2           |     |
• The transformation function becomes
  g(f) = ((f -100)/50)*(255)+0,  (for 100 ≤ f ≤ 150)
12

Linear Stretching
13

Histogram Equalization
An automatic and non-linear way of stretching.
Spreading the frequencies in an image (or
equalizing the image) with the formula given:

– k:  a certain gray-level (intensity)
|                                 |     |       | 𝑠 = | 𝑇(𝑟 ) |     |
| ------------------------------- | --- | ----- | --- | ----- | --- |
| r : input intensity (can take r |     | = k)  | 𝑘   | 𝑘     |     |
| –                               |     |       |     |       |     |
| k                               |     | k     |     |       |     |
𝑘
| – s : processed intensity (for k)  |                         |     |     |     |     |
| ---------------------------------- | ----------------------- | --- | --- | --- | --- |
|                                    |                         |     | =   | 𝑃(𝑟 | )   |
| k                                  |                         |     |     | ∑   | 𝑗   |
| – P(r                              | ): the probability of   |     |     | 𝑗=1 |     |
j
| occurrence* of intensity j  |     |     |     | 𝑘   |     |
| --------------------------- | --- | --- | --- | --- | --- |
𝑛
𝑗
=
| n : number of pixels with intensity j  |     |     |     |     |     |
| -------------------------------------- | --- | --- | --- | --- | --- |
| –                                      |     |     |     | ∑   |     |
𝑛
j
𝑗=1
| – n:  | the total number of pixels  |     |     |     |     |
| ----- | --------------------------- | --- | --- | --- | --- |
* is equal to probability distribution function of intensity j, which turns out to be n/n
|     |     |     |     | j   | 14  |
| --- | --- | --- | --- | --- | --- |

Equalization Transformation Function
𝑠 = 𝑇(𝑟 )
𝑘 𝑘
15

Equalization Transformation Functions
Functions used to equalize different images
16

Equalization Examples
2
17

Equalization Examples
3
18

Equalization Examples (cont…)
4
19