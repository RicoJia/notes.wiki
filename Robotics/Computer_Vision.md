- motion vector: we want to minimize the number of bits for representing a pixel in a given frame
  - frame is an image at a given time
  - If this is the first frame, don't do anything
  - For second frame
    1. say you have NxN pixel blocks
    2. You search an NxN block in the previous frame, such that
      the average pixel-by-pixel intensitity difference is minimum
    3. The displacement between the two blocks is "motion vector"
  - Search algorithm will quickly find that displacement




- Intro to computer vision (free course on Coursera)
  1. https://classroom.udacity.com/courses/ud810
  2. microsoft kinect (**cambridge, revolutionary for skeleton tracking**) 
  3. why this is hard, seeing is called "percept"
    <p align="center">
    <img src="imgs/whyhard.png" height="300" width="400"/>
    <figcaption align="center">Your eyes perceive differently than intensity</figcaption>
    </p>
  4. Outline: 
    - image processing 
    - Camera Models
    - Features and matching
    - lightness and brightness
    - image motion
    - motion and tracking 
    - classification and recognition
  5. Opencv was from intel, then willow garage, then openrobotics, now non-profit


- Computer Vision
  - link: https://web.stanford.edu/class/cs231a/syllabus.html
  - what is camera calibration: 
    - pose, focal length

  - recovering 3D models of the environment: Armeni etal.2016
  - Image Processing Basics  
    1. Histogram, histogram equilization
    2. thresholding
    3. Convolution
    4. Sharpening & edge detection
    5. morphological operations
    6. Image Pyramids
  - Practice: 
    1. Corner Detection
    2. Keypoint matching
    3. App using keypoints
  - Segmentation
    1. contiyrs
    2. Contour property
    3. Line detection, circle detection, blob detection
    4. watershed segmentation
  - people counting 
    1. Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian 
    3. OpenCV tracking API, filtering by color
  - Moving object tracking- Object Detection 
    1. Cascade Classifier
    2. HOG: pedestrian Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian
    3. Deep Learning Model

## Image Processing 
1. Image is a function ```f(x,y)```, and you can plot their values: 
  <p align="center">
  <img src="imgs/image_func1.png" height="200" width="200"/>
  <figcaption align="center"></figcaption>
  </p>  

  <p align="center">
  <img src="imgs/image_func2.png" height="200" width="200"/>
  <figcaption align="center"></figcaption>
  </p>

  - smoothing of a function = blurring of an image
    <p align="center">
    <img src="imgs/blur.png" height="200" width="400"/>
    <figcaption align="center">Blur = smoothing</figcaption>
    </p>

  - image will have a min, max, even negative nums
    - 255 is a pure incident  

  - image: --> x(j), |
                     V y(i)
  - **MATLAB indexing starts at 1**
2. Filter: 
  - **average filter is always odd.** 
  - moving average with a uniform one [1,1,1,1]*0.25, in 2d, it's called box filter
    <p align="center">
    <img src="imgs/box_filter.png" height="200" width="400"/>
    <figcaption align="center">caption</figcaption>
    </p>

  - moving average non-uniform one, with 4 in the middle, can preserve the "characteristics"
    [1,2,4,2,1] (middle one is the one x current val, this is also the kernel, or mask)
    <p align="center">
    <img src="imgs/moving-average.png" height="200" width="300"/>
    <figcaption align="center">moving average preserves characteristics</figcaption>
    </p>

    - in 2d, it's a "Gaussian filter"
      <p align="center">
      <img src="imgs/gauss1.png" height="200" width="300"/>
      <figcaption align="center">Gaussian filter</figcaption>
      </p>

      <p align="center">
      <img src="imgs/gauss2.png" height="200" width="300"/>
      <figcaption align="center">looks like Gaussian function</figcaption>
      </p>

    Gaussian filter will be smoother, cuz a single pixel convoluted with a gaussian filter is still a blob
    <p align="center">
    <img src="imgs/gauss3.png" height="200" width="400"/>
    <figcaption align="center">Gaussian filter is smoother than box filter</figcaption>
    </p>

    - **Note that Gaussian filter's first term (aka normalization coefficient, which affects brightness) is 1/(2pi*sigma), not 1/(sqrt(2p) * sigma)**

    - **the word isotropic means "circularly symmetric"**

  - size of the kernal is not "the bigger kernal", bigger here means the **standard deviation of gaussian**. 
    - the size of the kernel is the bigger the better,because it will provide smoother performance.
    - the bigger the kernel, the blurrer it will be 
    
2. Filters
  - If a filter does cross-correlation with an impulse, you get "flipped version" of the impulse
    <p align="center">
    <img src="imgs/convolution.png" height="100" width="300"/>
    <figcaption align="center">Impulse response is flipped!</figcaption>
    </p>

    - Convolution is when you don't have filter or the image "flipped" around a pixeli (or rotate by 180 deg). you flip a filter (about the center), then move it around the image, multply and add.
    - So the impulse response of a filter will be the impulse response itself
    - **when the filter is symmetric, cross-correlation and convolution give you the same result.**  
    - Convolution properties: 
      1. ```f*g = g*f```
      2. ```f*(g*h) = (f*g)*h```
      3. del(f * g) = del(f) * g, here ```del f = del (f)/del(x)``` (useful in edge detection)
    - Complexity
      - a convolution: NxN filter on an MxM image, that'd be ```N^2M^2``` multiplcations and additions
      - if you have linearly separable filter: ```C*R```
        ```
        [1
         2  * [1 2 1] = 
         1]

                        [1 2 1
                         2 4 2
                         1 2 1]
        ```
        The complexity is (C * R) * F = C * (R*F) = 2xN x M^2
  - with zero-padding, dark edge will "leak in" after filtering
    <p align="center">
    <img src="imgs/darK-edge.png" height="200" width="200"/>
    <figcaption align="center">Dark Edge</figcaption>
    </p>

  - Unsharp Mask: just  (could be done with chemicals, because it's a blurry version of the original), then you do ```F - M```, you will get a sharper picture
    ```
        [1 2 3    [1 1 1
     M=  2 3 4  -  1 1 1
         3 4 5]    1 1 1]
    ```
  - Median filter: to remove salt-pepper noise (random spikes here and there), by finding the median of the neighbor. Because here we're assuming image as a function should be "continuous". We also call it **edge-preserving**
    <p align="center">
    <img src="imgs/median_filter.png" height="150" width="400"/>
    <figcaption align="center">Median Filter</figcaption>
    </p>
  

3. Filters as templates
- A template is a "pattern" that we're looking for. When a filter cross-correlates itself, it gets its highest value when being with a similar pattern
- The technique we use is called "normalized correlation"
  1. Scale all filter values so their standard deviation become 1
  2. Scale the local patch values so their standard deviation become 1 as well
  3. do the correlation across the image, and find the patch with the highest value
- template can only work for the exact same images

4. edge detection: 
  1. edge is sudden decrease/increase in pixel values
