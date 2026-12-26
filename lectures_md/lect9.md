CENG 391
Introduction to Image
Understanding:
Deep Learning and
Object Detection II

Object Detection - Recap
Remember the object detection task.
Multiple outputs:
- Bounding box
- Label
- Score
2

Object Detection - Recap
And the sliding window approach
This step could be HOG.
3
Slide source: CAP4453 Robot Vision Lecture Notes, University of Central Florida

Feature Engineering
Designing features is often time-consuming,
difficult and requires expert knowledge
4
Slide source: CAP4453 Robot Vision Lecture Notes, University of Central Florida

Feature Learning
What if we replace feature engineering with feature
learning?
with machine learning
Feature Learning
(with machine learning
or deep learning)
5

What is Deep Learning?
They are neural
networks that solve
problems with large
amount of data.
• Huge number of
tunable
parameters
• Highly non-linear
6

Brain Neurons
(input)
(output)
7

Neuron Model
Neuron model:
𝑥 Θ
0 0
bias unit
𝑥
x 1 Θ
=1
0 𝑥 = 1
𝑥 Θ =
input wires
2
Θ
𝑥 2
x
output wire 3
1
Θ
3
x h (x) The parameters Θ are
2
Θ
also called ‘weights’.
x
3
Artificial neuron does the computation.
This computation is determined by a non-linear activation
function.
h (x)=f(ΘTx)
Θ
8

Multiple Layers

Neural Network is a bunch of neurons grouped in layers.
First layer is the input layer and last one (Layer 3 in this

example) is the output layer.
The layers in between are called hidden layers.

| x =1 | a (2)=1 |     |
| ---- | ------- | --- |
| 0    | 0       |     |
x
a (2)
1
1
h (x)
Θ
| x       | a (2)   |         |
| ------- | ------- | ------- |
| 2       | 2       |         |
| x       | a (2)   |         |
| 3       | 3       |         |
| Layer 1 | Layer 2 | Layer 3 |
9

Neural Network Learning
Neural network learns its own features:
What neural network does in this
example is similar to any machine
learning method, but it creates new
| features (activations a | (2), a (2), a | (2))   |
| ----------------------- | ------------- | ------ |
|                         | 1 2           | 3      |
and learns them.
10

Neural Network Intuition
As we go further in layers, more complex functions are
modeled and computed.
h (x)
Θ
Layer 1 Layer 2 Layer 3 Layer 4
Note: These are fully connected layers.
11

Forward Propagation
x
Given one sample ( ),
| a(1) | a(2) | a(3) | a(4) |
| ---- | ---- | ---- | ---- |
Forward propagation:
a
|     | (2) | a (3) |     |
| --- | --- | ----- | --- |
|     | 0   | 0     |     |
a
(1)
0
| Layer 1 | Layer 2 | Layer 3 | Layer 4 |
| ------- | ------- | ------- | ------- |
Here g(.)	represents a non-
linear activation function:
| sigmoid |     | ReLU |     |
| ------- | --- | ---- | --- |
12

Neural Network Intuition
More complex functions can learn more complex boundaries
13

Multi-class Classification Layer
Multiple output units:
| Pedestrian | Car | Motorcycle | Truck |
| ---------- | --- | ---------- | ----- |
Want                     ,                   ,
|  when pedestrian        when car  |     |   when motorcycle |     |
| --------------------------------- | --- | ----------------- | --- |
14

Cost Function: Softmax
𝑠
1
When we have an output vector (scores),
𝑠
h (𝑥) =
2
Θ
𝑠
3
we want to maximize the log likelihood,
or minimize the negative log likelihood of the correct class:
𝐿 = − log𝑃(𝑌 = 𝑦 |𝑋 = 𝑥 )
𝑖 𝑖 𝑖
𝑠
𝑒 𝑦
𝑖
𝐿 = − log
𝑖
𝑠
∑ 𝑒 𝑗
𝑗
Softmax function: converts
is the score for jth class, a vector of numbers into a
𝑠
𝑗
vector of probabilities
𝑠 is the score of the correct class.
𝑦
𝑖
15

Cost Function: Softmax
Our loss is the negative log likelihood of the correct class:
𝑠
𝑒
𝑦 𝑖
𝐿 = − log
𝑖
𝑠
∑ 𝑒 𝑗
𝑗
| Car | 3.2 | 24.5 | 0.13 | L  = -log(0.13) = 0.89 |
| --- | --- | ---- | ---- | ---------------------- |
i
normalize
exp
| Truck   | 5.1           | 164.0      | 0.87 |     |
| ------- | ------------- | ---------- | ---- | --- |
| Motorc. | -1.7          | 0.18       | 0.00 |     |
|         | unnormalized  | normalized |      |     |
scores
|     |     | probabilities probabilities |     |     |
| --- | --- | --------------------------- | --- | --- |
Higher score for correct class, 𝐿  becomes closer to 0.
𝑖
Lower score for correct class, 𝐿  goes to infinity.
𝑖 16

So far
We have seen:
- Analogy with the human neurons
- Layers of neural networks
- Forward propagation
- Cost function
But how do neural networks ‘learn’ actually?
Learning corresponds to determining the ‘weights’ of units.
These weights are optimized using a cost function.
17

Gradient Computation:
Backpropagation
(l)
|                                        | d   | =   | j           | l   |     |     |     |
| -------------------------------------- | --- | --- | ----------- | --- | --- | --- | --- |
| Notation:            “error” of unit   |     |     |   in layer  |     | .   |     |     |
j
For each output unit (layer 4)
| d (4) = | a (4) - | y   |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- |
| j       | j       | j   |     |     |     |     |     |
h (x)
θ j
|     |     |     |     | Layer 1 | Layer 2 | Layer 3 | Layer 4 |
| --- | --- | --- | --- | ------- | ------- | ------- | ------- |
For intermediate units, error
computation is a bit more complicated:
E.g.:
We ‘backpropagate’ the error, i.e. find out how much a unit is
responsible of the error.
18

Putting It Together
Training a neural network
1. Randomly initialize weights
2. Implement forward propagation to get for any
3. Implement code to compute loss
4. Implement backpropagation to compute partial derivatives:
5. Use gradient descent or an advanced optimization method with
backpropagation to minimize loss
Note: Loss is computed for a mini-batch of samples: 𝐿
∑ 𝑖
𝑖
Batch size means how many samples you see to do one cycle
of weight update. If you compute J over 8 samples and you
update the weights based on this J, then your batch size = 8.
19

Convolutional Neural Networks (CNNs)
Why not regular NN for images/videos?
• They don’t scale well for images: An image of size 32x32x3.
3072 weights for a single neuron in the first hidden layer.
• Moreover, we would like to preserve spatial structure
(which activations come from where in the image). CNNs
have neurons arranged in three dimensions: width, height,
depth.
Output:
Input:
1x1x10
32x32x3
20

A CNN Architecture
a fully-connected
a convolution a pooling
layer
layer layer
LeNet-5, LeCun 1998
Y. LeCun, L. Bottou, Y. Bengio and P. Haffner: Gradient-Based Learning Applied to Document
Recognition, Proceedings of the IEEE, 86(11):2278-2324, November 1998
21

Convolution Layer
Filters always extend the full
depth of the input volume
height
Convolution in image processing
image g, filter f
width
𝑎 𝑏
depth 𝑓(𝑠,𝑡)𝑔(𝑥 + 𝑠,𝑦 + 𝑡)
∑ ∑
𝑠=−𝑎𝑡=−𝑏
22

Convolution Layer
32x32x3 image
w
5x5x3 filter
results in one number (scalar)
the dot product between the filter
and a 5x5x3 chunk of the image
(5*5*3 = 75-dimensional dot product + bias)
wTx+b
23

Convolution Layer
32x32x3 image
w
5x5x3 filter
Sliding over all locations
results in ‘activation map’
We use 75 weights here
(compare with 30k weights in fully connected case).
24

Convolution Layer
32x32x3 image
w
5x5x3 filter
consider a second filter
(green one here)
25

Convolution Layer
If we have 6 5x5 filters, we get 6 separate activation maps.
We stack these up to get a “new image” of size 28x28x6!
26

Convolution Demo
Input volume w=5, h=5, d=3.
two filters of size 3x3x3,
stride of 2, zero padding of 1.
Output = (5-3+2)/2 + 1 = 3.
27

Convolution Demo
28

Convolution Demo
An example for second filter.
29

ConvNet
In the simplest sense, ConvNet is a sequence of
convolution layers, interspersed with activation functions.
30

Pooling Layer
• makes the representations smaller and more manageable
• operates over each activation map independently
31

FC: Fully Connected Layer
Contains neurons that connect
to the entire input volume, as in
ordinary Neural Networks.
32

ConvNet: preview
33

What Filters a CNN Learns?
Filters activate when they see some type of visual feature such as
an edge or a blotch of some color on the first layer, or eventually
wheel-like patterns on higher layers.
34

Case Study: LeNet-5
[LeCun et al. 1998]
Conv filters were 5x5, applied at stride 1
Subsampling (Pooling) layers were 2x2 applied at stride 2
Architecture is [CONV-POOL-CONV-POOL-CONV-FC]
You can see this layer as 120@1x1
obtained with 120 5x5x16 filters
35

Case Study: AlexNet
[Krizhevsky et al. 2012]
Input: 227x227x3 images
5 CONV layers (with 3x3 filters)
3 interleaved Max-Pool layers
3 FC layers (last one’s size is 1000, class scores)
60 million parameters
First use of ReLU
ImageNet top-5 classification error 16.4% (second best: 26%)
36

ImageNet Classification Challenge:
Winners
First Improved
CNN-based hyperparameters
winner over AlexNet
37

ImageNet Classification Challenge:
Winners
Source: Max Planck Institute — The Emerging Science of Machine Learning Benchmarks.
This is an ImageNet model-accuracy timeline.
38

Object Detection with CNNs
Having seen CNNs, how can I use them
for object detection?
39

Sliding Window Approach (Obsolete)
Overfeat1 used many sliding windows and multiple scales.
non-max
suppres.
1Sermanet et al,“Integrated Recognition, Localization and Detection using Convolutional
40
Networks”,2014

Faster R-CNN1
Insert a Region Proposal
Network (RPN) after the
last convolutional layer.
RPN is trained to produce
region proposals to the
classifiers.
1Ren et al, “Faster R-CNN: Towards Real-Time Object Detection with Region
Proposal Networks”, NIPS 2015 41

Faster R-CNN: Region Proposal Network
Slide a small window on
the feature map
Build a small network to:
Two sibling • classify object or not-
FC layers
object, and
• regress bbox
A layer to
(here regression refers to
construct
feature estimating [x,y,height,width])
vector
Sliding windows may
seem inefficient but it is
done one time to propose
regions.
42

Faster R-CNN: Training
After RPN, use RoI Pooling
and an upstream classifier
and a bbox regressor.
Jointly training four losses
- RPN classification
(object / not object)
- RPN regress box
coordinates
- Final classification score
(over classes)
- Final box coordinates
(proposal -> box)
43

Detection without Proposals: YOLO
Within each grid cell:
- Regress from each
of the B base boxes
to a final box with 5
numbers:
(dx, dy, dh, dw,
confidence)
- Predict scores
(class probabilities)
for each of C
Get a set of base boxes
classes
centered at each grid cell
Output:
Here B = 3
7 x 7 x (5 * B + C)
Redmon et al, “You Only Look Once: Unified, Real-Time Object Detection”, CVPR 2016
Liu et al, “SSD: Single-Shot MultiBox Detector”, ECCV 2016
44

Detection without Proposals: YOLO
Regression from image to 7 x 7 x (5 * B + C) tensor.
In YOLO paper, CNN has 24 conv layers followed by 2 FC layers.
Redmon et al, “You Only Look Once: Unified, Real-Time Object Detection”, CVPR 2016
45

Detection state-of-the-art: YOLOv26
Ultralytics officially released YOLOv26 on January 14, 2026
| Yolo26n, | yolo26s, | yolo26m, | yolo26l, | yolo26x |
| -------- | -------- | -------- | -------- | ------- |
|          |          |          |          |         |
Figure source: Ultralytics Yolo Docs
https://docs.ultralytics.com/models/yolo26
46

Instance Segmentation:
Detection and Segmentation Together
Instance segmentation
MASK R-CNN
Kaiming He, Georgia Gkioxari, Piotr Dollár, and Ross Girshick “Mask R-CNN”, arXiv 2017 47

Mask R-CNN: Very Good Results!
He et al, “Mask R-CNN”, arXiv 2017
Video demo prepared by Karol Majek, available at https://www.youtube.com/watch?v=OOT3UIXZztE
48

What other computer vision problems
we can solve with deep learning?
• Style transfer
• Generative models (GANs)
• Generating photos
• Image-from-text and Inpainting (ChatGPT Image
2.5)
49

Style transfer
A given ‘content’ is regenerated using a style image.
Ruder, Dosovitsky, Brox, “Artistic style transfer for videos”, Arxiv 2016
Video available at https://www.youtube.com/watch?v=Khuj4ASldmU 50

GANs
Generative Adversarial Networks: A two-player game
Generator network: try to fool the discriminator by
generating real-looking images
Discriminator network: try to distinguish btw. real and fake
After training, use generator
network to generate new images
Ian Goodfellow et al., “Generative Adversarial Nets”, NIPS 2014 51

GANs
Tero Karras, Timo Aila, Samuli Laine, Jaakko Lehtinen, “Progressive Growing
of GANs for Improved Quality, Stability, and Variation”, ICLR 2018.
Video available at https://www.youtube.com/watch?v=XOxxPcy5Gr4 52

Text-to-image and Inpainting
OpenAI officially released ChatGPT Images 2.5 on September 8, 2026
Source: https://openai.com/index/introducing-chatgpt-images-2-5/
53