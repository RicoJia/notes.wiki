========================================================================
## Related Topics
========================================================================
1. motion vector: we want to minimize the number of bits for representing a pixel in a given frame. found by minimizing this: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130527388-751e7aa2-79b1-45be-ae35-4eb6238f6146.png" height="50" width="width"/>
    </p>
    - invented for video encoding. Each intensity is [0,255], but if you can find pixel correspondences, you just need to specify the vector, and delta Intensity.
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
      <img src="https://user-images.githubusercontent.com/39393023/131609993-20cd491a-eaac-4387-9026-1acd955d2435.png" height="200" width="width"/>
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

========================================================================
## Image Processing 
========================================================================
1. Image is a function ```f(x,y)```, and you can plot their values: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131610119-55bc4b37-1faf-4193-87fe-ae60e8ca5744.png" height="200" width="width"/>
    </p>
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131610124-6a7d643d-6f0e-47af-8d81-999e61c0aca8.png" height="200" width="width"/>
    </p>

    - smoothing of a function = blurring of an image
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610178-f0c79251-7e96-4f70-9cd1-01b88d746d94.png" height="200" width="width"/>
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
        <img src="https://user-images.githubusercontent.com/39393023/131610264-4eb87957-7892-4117-baa0-c0d69b0a0b4d.png" height="200" width="width"/>
        </p>

    - moving average non-uniform one, with 4 in the middle, can preserve the "characteristics"
      [1,2,4,2,1] (middle one is the one x current val, this is also the kernel, or mask)
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/131610324-299aadfb-82e8-466c-82fc-63348aaeaad5.png" height="200" width="width"/>
      </p>

    - in 2d, it's a "Gaussian filter"
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610351-b28905ac-857c-447f-a329-ba80afe2dd89.png" height="200" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610337-6babc05a-6044-4025-9dce-36b787a6c698.png" height="300" width="width"/>
        </p>

    - Gaussian filter will be smoother, cuz a single pixel convoluted with a gaussian filter is still a blob
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610557-de15ad75-4d03-4aac-8cce-f4e1404e99cf.png" height="200" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

    - **Note that Gaussian filter's first term (aka normalization coefficient, which affects brightness) is 1/(2pi*sigma), not 1/(sqrt(2p) * sigma)**

    - **the word isotropic means "circularly symmetric"**

  - size of the kernal is not "the bigger kernal", bigger here means the **standard deviation of gaussian**. 
    - the size of the kernel is the bigger the better,because it will provide smoother performance.
    - the bigger the kernel, the blurrer it will be 
    
2. Filters
    - If a filter does cross-correlation with an impulse, you don't get "flipped version" of the impulse
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610626-7d646252-a697-4730-9ca4-5a6dfb162fce.png" height="200" width="width"/>
        <figcaption align="center">Impulse response is flipped!</figcaption>
        </p>

    - Convolution is when you do have filter or the image "flipped" around a pixeli (or rotate by 180 deg). you flip a filter (about the center), then move it around the image, multply and add.
    - So the impulse response of a filter will be the impulse response itself
    - **when the filter is symmetric, cross-correlation and convolution give you the same result.**  
    - Convolution properties: 
      1. ```f*g = g*f```
      2. ```f*(g*h) = (f*g)*h```
      3. del(f * g) = del(f) * g, here ```del f = del (f)/del(x)``` (useful in edge detection)
    - Complexity
      - a convolution: NxN filter on an MxM image, that'd be ```N^2M^2``` multiplcations and additions
      - if you have linearly separable filter: ```C*R```, think of the two as padded 3x3 matrices, 
        ```
        [1
         2  * [1 2 1] = 
         1]

                        [1 2 1
                         2 4 2
                         1 2 1]
        ```
        The complexity is ```(C * R) * F = C * (R*F) = 2xN x M^2 ```
    - with zero-padding, dark edge will "leak in" after filtering
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610761-3bc0b648-cb2b-4840-ac4d-f957b8172fd6.png" height="200" width="width"/>
        </p>

    - Unsharp Mask: just  (could be done with chemicals, because it's a blurry version of the original), then you do ```F - M```, you will get a sharper picture
      ```
          [1 2 3    [1 1 1
       M=  2 3 4  -  1 1 1
           3 4 5]    1 1 1]
      ```
    - Median filter: to remove salt-pepper noise (random spikes here and there), by finding the median of the neighbor. Because here we're assuming image as a function should be "continuous". We also call it **edge-preserving**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610826-143d4f00-f691-4894-b2e3-26582d49f101.png" height="200" width="width"/>
        </p>


3. Filters as templates
    - A template is a "pattern" that we're looking for. When a filter cross-correlates itself, it gets its highest value when being with a similar pattern
    - The technique we use is called "normalized correlation": ```Normalised_CrossCorr = (1/N)*sum((x-mean(x))*(y-mean(y)))/(sqrt(var(x)*var(y));```
        1. Scale all filter values so their standard deviation become 1
        2. Scale the local patch values so their standard deviation become 1 as well
        3. do the correlation across the image, and find the patch with the highest value
    - template can only work for the exact same images

========================================================================
## Morphology
========================================================================
1. disparity: **In Stereo Vision, disparity is the difference in pixel of the same point, x_l - x_r**
    <p align="center">
    <img src="https://johnwlambert.github.io/assets/stereo_vision_setup.jpg" height="400" width="width"/>
    </p>

    1. Have a window (xl) to compare similarity for
    2. Going along epipolar line, in a search region, slide along the window, find window (xr) has the highest similarity score
    3. For pixel xl, the disparity value is |xr-xl|. That's the disparity value
    4. **A good general workflow is: ** ```fish eye camera view -> projection (fish eye to surface projection will cause downscaling)``` -> ROI generation (thresholding disparity values) -> ROI mask (reproject the mast back to the fish eye view)

========================================================================
## Edge Detection: 
========================================================================
1. edge is sudden decrease/increase in pixel values, perpendicular to the image gradient 
    - a gradient in image is by using the difference equation: (f(x+1) - f(x)/1) = (f(x+1) - f(x))
    - so you can use a small filter: x direction: [-1,1], y direction [-1,1]T (assumey is going down from top left corner)

### Sobel Operator
1.  Sobel Operator is an edge filter: 
    ```
      G_x: : comes from a smoothing filter [1,2,1]/4 and [-1, 0, 1]/2 (see above for the 2)
      [ -1, 0, 1]
      [ -2, 0, 2] * 1/8
      [ -1, 0, 1]

      G_y: 
      [ 1, 2, 1]
      [ 0, 0, 0] * 1/8 (y goes up, which is the opposite of the above direction)
      [ -1, -2, -1]

      Ax = G_x * A  (A is original image, * is correlation, convolution will flip the image, but if you flip the filter first, doesn't matter)
      Ay = G_y * A  (A is original image, * is correlation)
      G = sqrt(A_x^2 + A_y^2)   (this is the gradient at each pixel, A_x, A_y are pixel values)
      theta = atan(A_x/A_y), the direction of the gradient (atan2)
    ```
    - the 1/8 is important, otherwise normalization will not be correct, and edges will be wrong
    - In real life, you just calculate ```G``` at each image, then plot it, and you can even threshold
    - there's Prewitt, Roberts filters that're similar
        - the 1/8 is important, otherwise normalization will not be correct, and edges will be wrong
        - In real life, you just calculate ```G``` at each image, then plot it, and you can even threshold
        - there's Prewitt, Roberts filters that're similar

3. Noise reduction: in real world, noise will create lots of high gradients

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131610963-95e94f24-2c92-4ecf-8ade-941fcfa51e56.png" height="100" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131610964-cb088b8e-d070-4fa5-83bd-b617d0cd1a7d.png" height="200" width="width"/>
        <figcaption align="center">More edges in noisy pictures</figcaption>
    </p>


3. Therefore we need to smooth the pic first: (take x direction for example) (so this is different smoothing than sobel operator)
      ```
      del(h * f)/del(x) = del(h)/del(x) * f
      ```
      - smoothing function h, and h' are, which will save us from a whole differentiation cycle. 
      - This is because differentiation allows associativity, and associaitivity allows us to get direvative of the filter.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610967-05e9b3f8-5875-45b6-9b97-1b2b8b7c8f79.png" height="300" width="width"/>
        </p>

      - How do we know where there's a peak? use second derivative. We can identify extremas 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610971-65d34584-0419-4d8d-83cc-df9f19703b9c.png" height="200" width="width"/>
        <figcaption align="center">Second Order Derivative</figcaption>
        </p>

      - To visualize the first order derivative of the fitlers: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610972-de2d16d2-eeda-4726-ba71-132c5bd9cc7c.png" height="300" width="width"/>
        <figcaption align="center">Visualization of First Order Derivative of Smoothing Filters</figcaption>
        </p>

      - The bigger the smoothing filter, the less noise will be incorporated
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610973-d202737c-262b-481d-813a-2aedf8f20589.png" height="200" width="width"/>
        <figcaption align="center">Smoothing Filter</figcaption>
        </p>

### Canny Edge detection: 
1. Developed by Jhon Canny, as his masters thesis
2. 4 steps: Smooth, Thresholding (find the significant edges), Thinning (Replace a fat edge with a thin one.), Link separate contours
    1.  Smoothed - image gradient (Like Sobel)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610957-89d8aad2-bce6-4a9c-88c5-3a6eab218a2c.png" height="300" width="width"/>
        <figcaption align="center">Smoothing + Image Gradient</figcaption>
        </p>

    2.  Threshold
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610960-b1168fe4-5dde-4de0-9f12-d63266ebe6f6.png" height="300" width="width"/>
        <figcaption align="center">Thresholding</figcaption>
        </p>
    3. Thinning, aka non-maximum suppresion. I will keep the strip that exceeds the threshold the most. (i.e, find the local maxima in the edge)
       <p align="center">
       <img src="https://user-images.githubusercontent.com/39393023/131610951-2ff8e38f-755a-4fe4-bee4-600e17e7d68c.png" height="200" width="width"/>
       <figcaption align="center">Thinning</figcaption>
       </p>

       <p align="center">
       <img src="https://user-images.githubusercontent.com/39393023/131610958-3c4d632a-bddc-458a-8ba5-13a52facf124.png" height="300" width="width"/>
       <figcaption align="center">Thinning Result</figcaption>
       </p>

    4. Linking: Link broken Contours together, really cool
        - Two threshold for thresholding: high one for "strong" edges, low one for  "weak edges". Connect strong edges and weak edges together. Here **we assume we want to keep weak edges that are linked to strong edges.**

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610952-a8a2a8e5-3f69-4ff3-8af7-2cca87255b5d.png" height="300" width="width"/>
        <figcaption align="center">Linking</figcaption>
        </p>

### Hough Transform
1. finding a line! Finding a circle
    - it's actually "fitting a line", because you may have gaps, noise, etc. 
    - each edge point will get to vote, including the noisy ones, but the noisy ones shouldn't be consistent enough for a good feature
    - Hough transform vote for lines
    - A point in xy space is a line in Hough space (k-b space), then you plot those lines, and whichever bin has the most votes, will win
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610976-1c3774d7-8d1c-4a69-bc18-7f47e4fae44a.png" height="200" width="width"/>
        <figcaption align="center">Hough Space</figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610979-541dca90-e160-4514-87b2-c4c52986203e.png" height="200" width="width"/>
        <figcaption align="center">Voting</figcaption>
        </p>

    - but ```y=kx+b``` suffers from vertical slope. So we use parametric representation: ```d = xcos(theta) + y sin(theta)```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610982-56a9575f-dc0a-4f88-acb0-3ff38ab054c9.png" height="200" width="width"/>
        <figcaption align="center">A point in x-y space will become a sinusoid in d-theta space</figcaption>
        </p>

        - theta: [0,2p), d>0
    - Algorithm: the bins are also called "Hough Accumulator Array". 
        1. Initialize each bin to 0
        2. for a given (x0, y0), iterate thru theta, then calculate d. 
        3. Find the (theta, d) with the max value
    - complexity: K^2 * (k bins along each dimension.)
    - E.g: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610980-bbc5b04a-dfde-4495-95a8-6a321778460a.png" height="200" width="width"/>
        <figcaption align="center">A perfect line is that bright spot </figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131610983-6550b105-924b-496f-8e62-acd442cff394.png" height="200" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

    - Cautions: 
        1. you may want to take a look at probablistic Hough Transform, which samples points to find the best fit. 
        2. Noise can bump you off, so you may want to smooth the edges a bit more
    - Extensions: 
        1. use gradient imgs (del(f)/del(x), del(f)/del(y)) instead of just one edge pic, so for each edge pixel will only vote for thetas close to the gradient orientations.
        3. **you can use hough transform, instead of regression, to find circles.**
        4. Give stronger edges more votes
6. Hough Transform for a circle!
    1. assume you know r, then all you do is vote for (a, b)    
    2. If you don't know r, then it's a pain  
    3. But if you have gradient, you can check if (a,b) generates a radius that corresponds to the gradient
7. Pros & cons: 
    1. pros: 
        - Some robustness to noise
        - Occlusion is fine, cuz all points are processed independently
        - can detect multiple models in a single pass
    2. Cons: 
        - Complexity goes exponential as number of params go up
        - Detected targets can be spurious
        - difficult to pick a good bin
8. Generalized Hough Transform
    - generalized hough transform: 
        1. You have a template, and an image, you're going to search fro the template in the image. 
        2. The template has irregular shape, so you can't express it in parametric eqns. 
        3. For simple case where shape and location don't change, Instead, you express it like this: 
            ```
              1. Find centroid (Xc, Yc) in template (offline)
              2. Find edges in centroid
              3. For each edge k (a,b), Calculate its distance to Xc,Yc dk, the angle of (Xc - a, Yc - b), theta_k
              4. Build an R table, based on the orientation of its gradient, Phi_i
                  Phi1 (dk, theta_k)
                  phi2 (dm, theta_m), (dn, theta_n)
                  ....
                  Because we may have parallel edges, we may have multiple entries under a single Phi
              5. In the image, identify the blobs, and find its edges. (Online)
              6. For each blob, 
                    a. For each edge point on the blob, 
                        1. get its gradient direction, Phi_i
                        2. look up (dm, theta_m), (dn, theta_n)... under Phi_i, 
                        3. then calculate the corresponding reference point (x1, y1), (x2,y2), and increase their votes. 
                    b. Once you're done with all edges, find the pixel with most votes. If the votes are more than a threshold, 
                    then we think: 1. the blob matches the template 2. the pixel is the location of the contour
              7. Move on to the next blob, repeat 6. 
            ```
    - generalized Hough Transform with random scale and orientation: 
        1. sample scale space: S1, S2 ...
        2. For each scale, do the above

    - edges are old. Features (code words) will be more prevalent. 
        ```
          1. Features (like Harris Corner), are small image patches. They represent a code word? Equivalent to "edge" here
          2. Offline, using a centroid, features develop an R-table for codeword and displacement(feature, centroid). 
          3. Online, identify each feature, and their blobs, following the same idea.
        ```

    - Hough Forest: with classifiers like random forrest, using voting for displacement, orientation with features
            
========================================================================
## Fourier Transform
========================================================================
1. Aliasing happens when sampling frequency is lower than 2 times of the highest fequency in the signal, like jagged lines
    - a set doeson't have to be orthogonal, just independent is fine.
    - fourier transform in image analysis:

      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121304615-33035880-c8c2-11eb-9c48-c7b1624518a1.png" height="300" width="500"/>
      <figcaption align="center">Lower frequency vs high frequency</figcaption>
      </p>

    - computer vision
2. frequency analysis
    1. ringing: after removing some high frequency
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121471002-9bb30980-c984-11eb-9ab5-26931407266e.png" height="200" width="200"/>
      <figcaption align="center">Ringing</figcaption>
      </p>

    2. Getting rid of low frequency components is like edge image
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121471052-b08f9d00-c984-11eb-8f55-cd375c7dcd39.png" height="200" width="200"/>
      <figcaption align="center">"Edge images created by high pass filter" </figcaption>
      </p>

    3. accentuate low frequncy will give u stronger edges
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121471104-c4d39a00-c984-11eb-8480-497cbb416887.png" height="200" width="200"/>
      <figcaption align="center">Stronger edges with weaker low frequency components</figcaption>
      </p>

    4. Some interesting patterns
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121471192-e16fd200-c984-11eb-909b-15a399b702ae.png" height="200" width="200"/>
      <figcaption align="center"></figcaption>
      </p>

    5. horizontal line in 2D FFT:
      - in 1d, [1,1,1,1,1] (frequency domain) is impulse response [0, 0, 1, 0, 0]
      - in 2d,it's equivalent to summing up e(...x,y) * u(x,y) along y first, then along x (order here doesn't matter)
        [link](https://blogs.mathworks.com/steve/2010/09/22/fourier-transforms-vertical-lines-and-horizontal-lines/)
      - a perfect fourier transform assumes periodic signal (images wrapped around and around). So if you have a dark edge at the bottom of your image, you get sharp edge on Fourier analysis.
          - **use a gaussian filter (on the whole thing?)**

    6. multiplication in spatial/frequency = convolution in frequency/spatial
    7. What is Fourier Transform? note amplitude (A), phase (phi) are both encoded in F(w)
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121561014-b49bd900-c9dd-11eb-8f2a-5da4f7fdf4d2.jpg" height="400" width="200"/>
      <figcaption align="center">Fourier Transform Derivation</figcaption>
      </p>

    8. If mask and image are big, use the "Fourier Trick"

    9. A gaussian in spatial space is also a gaussian in frequency domain. But, the sigmal will be inverse. So: the larger spatial sigma is (of the kernel), the narrower it is in frequency domain, so the lower frequency it allows to pass.
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121573651-1d3d8280-c9eb-11eb-9b51-a89ed5c3feb9.png" height="200" width="width"/>
      <figcaption align="center">Gaussian kernal's sigma is inversed in frequency domain</figcaption>
      </p>

      - Effect of Gaussian 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121590102-85955f80-c9fd-11eb-91e0-cd1a275f7d57.png" height="300" width="width"/>
        </p>

    10. ringing and its counterpart (which cancels ringing)
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121590391-e329ac00-c9fd-11eb-95fb-5f4f7e8c38d5.png" height="300" width="width"/>
      </p>

    11. box filter is a sync in frequency domain. ```sinc = sin(x)/x```. See the ripples? they cause the jagged thing in spatial domain.
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121599638-f5f5ae00-ca08-11eb-8d7d-3f843d345169.png" height="200" width="width"/>
      </p>

      - sinc in frequency is a box in spatial as well!
      - **So why you don't want to just cut out the high frequencies!** which will introduce ringing

### More Fourier Transform
1. One Impulse Train (Shah Function) in space is another impulse train in frequency domain
    - Derivation
    ![IMG_0037](https://user-images.githubusercontent.com/39393023/121796544-58a0a280-cbdf-11eb-9f19-5d21e932f696.jpg)
    - when T-> 0, then there's just one impulse in time domain, and we get a solid 1 in frequency domain
    - Because of shah function, Nyquist Theorem was developed afterwards. 
2. Aliasing
    1. if you have too few samples, you can't tell if it's high frequency or low frequency
    2. Your eyes' framerate are not that high, so you may see wheels turn backwards, then forwards. That's aliasing
    3. AntiAliasing: Use low-pass filters. This is better than aliasing. 
      - low pass filtering in inputing
      - During reconstruction (like in audio), use low-pass filter on the output again, cuz we know the input signals should be thrown away
    4. Nyquist Theorem
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121796529-39a21080-cbdf-11eb-986e-68d2fd122a08.jpeg" height="500" width="width"/>
      <figcaption align="center">Convolution and Sampling</figcaption>
      </p>

      <p align="center">
      <img src="https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem#/media/File:AliasedSpectrum.png" height="300" width="width"/>
      <figcaption align="center">2B must < f </figcaption>
      </p>
    5. Anti-Aliasing Filter: to get rid of high freuqency components
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121796679-9d790900-cbe0-11eb-8e20-4d18a6a0e1ff.jpeg" height="300" width="width"/>
        <figcaption align="center">Anti-Aliasing Filter</figcaption>
        </p>

      - Have to use it before sampling, cuz after sampling, there's no way back!
    6. Application of Anti-aliasing filter: **when you downsample, to keep the edges better, apply AAF before downsample**
      - Downsampling: take every other row, for exampe
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121797376-6bb67100-cbe5-11eb-874b-a51be1baa971.png" height="300" width="width"/>
        <figcaption align="center"></figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121797378-6c4f0780-cbe5-11eb-9a25-52af1881182a.png" height="300" width="width"/>
        <figcaption align="center">Carving out every other row, column will lost some features</figcaption>
        </p>

      - use gaussian
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121797379-6ce79e00-cbe5-11eb-87c2-2d3ddd90813e.png" height="300" width="width"/>
        <figcaption align="center">AAF will keep the features instead of simply carving pixels out</figcaption>
        </p>

      - **Might be useful for facial recognition**

    7. Contrast: 
      - contrast is the range of [low, high]
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121797613-ef249200-cbe6-11eb-9c42-1acde121ebaf.png" height="height" width="width"/>
        <figcaption align="center">Contrast is the Range of intensity values</figcaption>
        </p>

      - human eyes are sensitive to different contrasts at different frequencies. **So you can leave out the high frequency high contrast stuff**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121797567-a240bb80-cbe6-11eb-9435-8f2da4179861.png" height="400" width="width"/>
        <figcaption align="center">Low contrast elements of High Frequency Can be left out</figcaption>
        </p>

    8. JPEG uses discrete cosine transform
        - similar to Fourier Transform, DCT gets some coefficients at each frequency, for each cosine (remember fourier transform is e^(j*2pi*w*t))
          1. disect the image into 8x8 sections
          <p align="center">
          <img src="https://user-images.githubusercontent.com/39393023/121798204-a242ba80-cbea-11eb-980b-eee8ca31fcda.png" height="400" width="width"/>
          <figcaption align="center">JPEG takes 8x8 pixels</figcaption>
          </p>

          2. for each 8x8 sections, convolve with each block in these filters: top left is low frequency, then along the x, y axes, f goes up. the rest (i,j) represents cos(f_i*f_j). 
          <p align="center">
          <img src="https://user-images.githubusercontent.com/39393023/121798205-a2db5100-cbea-11eb-93a9-ab2354080021.png" height="400" width="width"/>
          <figcaption align="center">Visualization of the JPEG filters</figcaption>
          </p>

          Then you get a component of each frequency. This is Discrete Cosine Transform
          DCT only works with real values, so it's great! But certain properties wont hold

          3. **Given human perception, we require different accuracies for different frequencies' components**
            - "Quantize" by rounding to the nearest value, e.g, 3 at top right, so (16/3=5)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/121798352-5f351700-cbeb-11eb-8781-562a77c1a988.png" height="350" width="width"/>
            <figcaption align="center">Quantization Table</figcaption>
            </p>

========================================================================
## Implementation
========================================================================
1. [Huffman Coding](https://www.youtube.com/watch?v=fPthQE7Li8M)
    1. The more frequently a letter (or a symbol) appears, the less bits we should use for them. **So we need to know how frequently a symbol may appear**
    2. However, now the problem is: if H is 0, E is 00, the HE (000) might be the same as EH. So the codewords must not create ambiguity. So they call this "non-prefix code"
    3. Huffman Coding comes to rescue. It generates a binary tree, Based on how frequent each char is.
    4. How to form a code for a set of symbols
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/122818222-c870f600-d28d-11eb-9e7d-22dfcf234ca3.jpeg" height="1200" width="width"/>
    <figcaption align="center">Forming a Huffman Tree</figcaption>
    </p>

    5. Why?
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/122818218-c73fc900-d28d-11eb-978d-1bc154aead5b.jpeg" height="300" width="width"/>
    <figcaption align="center">It can't be decoded into anything else, if you decode from start to end!</figcaption>
    </p>


    5. Working Example:

        - Notice how you can't decoded this into anything else: because the tree is a "full" tree, i.e, if a node has only one child, that child must be a leaf node.

    4. Some things to keep in mind:
        1. Every set of symbol needs to generate a customized code

        2. And The decoder must know the code (the Huffman table)

2. JPEG
    1. The input is a bmp image. with full on RGB values at each pixel.
    2. chroma sub-sampling: we can see brightness differences well, but not color differences. So JPEG throws away a lot of colors. The output is a **Y'CbCr** image.
        - Y is brightness, Cb is blue components, Cr is red components. Cb, Cr are chroma components.
        - successor of YUV (1950) for transmitting analog TV signals using less bandwidth than RGB. Also, it can have backward compatiblity with black&white TV. (using the fact that if RGB values are the same, they will be a point on the grey scale)
        - chroma means "color" in greek.
        - Y, Cb, Cr can be converted from RGB values. Where the brightness of a pixel, is determined by RGB value all together. (Similar to greyscale)
          <p align="center">
          <img src="https://user-images.githubusercontent.com/77752418/122811424-4ed50a00-d285-11eb-8548-e6bfa729ba82.png" height="height" width="width"/>
          <figcaption align="center">caption</figcaption>
          </p>

          <p align="center">
          <img src="https://user-images.githubusercontent.com/77752418/122810406-2dbfe980-d284-11eb-9d8c-c45053d98d21.png" height="250" width="width"/>
          <figcaption align="center">The higher a value is in dimension, the more "brightness" it has</figcaption>
          </p>

        - **So Y will be kept the same (since eyes are more sensitive to it), and Cb, Cr resolution will be decreased to save bits.**

    3. DCT & quantization
        - Separate an image into 8x8 chunks, then run DCT to get frequency components
          <p align="center">
          <img src="https://user-images.githubusercontent.com/77752418/122819132-e4c16280-d28e-11eb-9b16-caf91eb7dce1.png" height="400" width="width"/>
          <figcaption align="center">You can see the reconstructed images by adding the frequency components back</figcaption>
          </p>
        - For each 8x8 section, you get one number after you convolve it with a frequency pattern. That's called a **DCT term**. Quantization table is how to do the rounding. We want smaller terms for high frequency components
          <p align="center">
          <img src="https://user-images.githubusercontent.com/77752418/122820488-85645200-d290-11eb-9d1a-6e32e0b409d6.png" height="height" width="width"/>
          <figcaption align="center">How you get frequency components for compression</figcaption>
          </p>

        - Human eyes can't see changes occur in close proximity (high frequency components), so there're more low-frequency components, and fewer low frequency components. **Quality Factor controls how big the devisors are**

        - brightness is also quanized: low brightness values have lower resolutions.
        - Quality factor is how fine the quantization resolution can be
    4. Huffman coding


3. H264 Decoding
    1. Aka AVC. There's also H.265(HEVC), RM (real player 20 yrs ago ). H264 has AAC (audio), 80% from MJPEG compression
    2. Will compress on portions which don't move much. (**Temporal Compression**)
        - iframe (aka keyframe), is pretty much the same as MPEG frames. Requires **higher bit rate, lower processing power**. Also known as intra-frame
        - pframes are medium size, which illustrates difference s from the previous iframe, or pframes.
        - bframes will compare itself with the previous and the next iframe, pframe, or bframe. Smallest in filesize, but will introduce latency. **Camera Manufaturer can choose if bframes are used. **
        - QP means quantization Parameter (20-51)
    3. MJPEG is simply encoding frames into jpg.
    4. Spatial Compression: Compare the pixel values block by block, and find matching pixels. Say if a blob moves from position A to B, h264 should be able to find it.
    - Question: how does this work?

### cv2
1. depth - number of bits to represent a pixel
    - ```CV_32F``` is 32 bit float
2. Practice Experience:
    - convolution is just flipping the kernel, pad the image on both sides, and
        - the output size should be ```n = (img + 2*padding_size_one_side - kernel_size +1)```, so we can make the output image the same size as the input image!
    - ```cv2.filter2D``` applies correlation, not the real convolution.
        - **also, it doesn't work with RGBA**, only RGB!

