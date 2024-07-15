========================================================================
## General Goal 
========================================================================
1. Features are there to find matching points. 

2. We need: 
    1. Interest points identification 
        - **Precisely repeatable on multiple similar images.**
        - Compact: covers a small area
        - Much fewer features than pixels
    2. a descriptor. **so that each corner, edge is unique!**

3. Most feature descriptors are based on edge, corner formation. Colors are rarely used.
    - Generally, image gradient on RGB planes are quite correlated to each other. So doing on one plane might be enough
========================================================================
## Harris Corner Detection
========================================================================

1. When you have a **window, a region that may lie the corner**, if there's truly a corner, **the "Summed Square Error" of an image should be large, along all 8 directions of shifting.** 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130305721-4fdf6fdc-a2c8-4939-b37c-129ba7254dfa.png" height="300" width="width"/>
    </p>

    - window function ```w(x,y)```: in real life we may want to weigh each pixel, (like Gaussian, the further the pixel, the lesser weight), since simple wondow doesn't work too well.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/130270585-d68f36d9-c1bc-47bb-923b-9541428576ee.JPEG" height="300" width="width"/>
        <figcaption align="center"></figcaption>
        </p>

    - **Note:** For corner detection, need smoothing prior to taking derivative to reduce noise 

2. Since we're doing small shifts (like by one pixel), we can approximate the SSD difference in this small window. The Summed Square Error in Taylor Expansion
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130270589-996e4a3a-b822-4ae7-8fd3-c3ae31fcb016.JPEG" height="200" width="width"/>
    </p>


3. In 2D, it can be written in Matrix form
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130270591-a31978ac-5d4c-40c9-b2f3-d63c641ab78c.JPEG" height="200" width="width"/>
    </p>

4. Derivation of each term - note ```u, v``` are the same directions as ```x,y```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130270593-31d5bed4-785f-4588-b36c-3ceff97fae09.JPEG" height="500" width="width"/>
    </p>

5. Then finally, we find that it's an ellipse!
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131084880-bae8ba6e-c77e-4b2c-a7a9-0d30ca598778.jpeg" height="400" width="width"/>
    </p>

    - recap, a generic ellipse centered at origin: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131084935-468bcabd-b9c8-4ef3-8dd7-ba988d617b26.jpeg" height="150" width="width"/>
        </p>

6. What does this mean? This is ```E(u,v)``` of a pixel, i.e., the summed squared error of the pixel along one of the 8 directions. **In 1, we argued that if all 8 of them are high, then this is a corner**. 
    1. So, after the Taylor Expansion approximation, we find that M with large eigen-values will yield large ```E(u,v)``` for all directions. If one eigen value is small, then its ```E(u,v)``` along the corresponsing eigenvector of M will be small. 
        - M really is the summation of each invididual pixel's Squared Error, ```e(u,v)```, after second order taylor expansion. And ```e(u,v)``` turns out to be in this ellipsoid shape
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131152407-d01721e2-d83f-4546-983f-f70eb5965b8f.png" height="200" width="width"/>
        </p>


    2. For edges, moving the window along the direction perpendicular to the edge will yield large ```E(u,v)```, but moving along the other direction doesn't. So one eigen-values should be smaller. 
    3. For "flat" regions, both eigen-values should be small
    4. Explanation: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131086019-7da976ef-8414-49d4-acf4-496c32259514.jpeg" height="600" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

        - For all the summed terms of ```M```, if you plot ```(Ix, Iy)``` distribution of pixels in the window, find an enclosing ellipse around it, you may find it ROUGHLY (I haven't found its relationship with the summed error term yet) the same ellipse as well

7. So, the "Harris Corner Response Function", or R, measures if both eigen values are large: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131086384-5695ad54-a693-46f7-bd16-5cf01d92e8ac.png" height="50" width="width"/>
    </p>

    - recall ```det(M) = lambda1 * lambda2```
    - ```alpha = (0.04, 0.06)``
    - R is small for flat region, R is negative for an edge (one lambda is large, the other is small)

8. Harris Detector Algorithm: 
    1. Compute Gaussian Derivative at each pixel (Sobel)
    2. **For each pixel**, compute M matrix, for a small window
    3. Compute R for each pixel
    4. Threshold R
    5. Find local maxima of response function (nonmaximum-suppression)

10. Other corners: shi-tomasi, 1994, basically using the same M matrix, but cornerness is to find min(lambda1, lambda2), find local maximums. called **Good Features to Track**

11. Properties
    1. Invariant to rotation: 

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131229240-8aea8978-70c6-438b-b360-46c095605c87.JPEG" height="200" width="width"/>
        </p>

    2. Invariant to additive intensity changes, but not multiplicative changes: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131229243-280c198a-35e2-4f17-b882-8710a147c173.JPEG" height="300" width="width"/>
        </p>

    3. Not Invariant to scale changes!
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/131229244-2cc542fa-1d6a-4695-8de5-7dbed5bc936d.JPEG" height="300" width="width"/>
        </p>

13. Lambda Expression: function without name. The real value is calling an anonymous function inside another function.
    ```python
    b = lambda x:x+1	#input is x, return x+1
    print b(1)
    ```
### Non-Maximal-Suppression
1. non-maximal-suppresion: **select non-overloapping objects**. Algorithm:
    1. Come up with a bunch of windows and evaluate score
    2. Select the window with the highest score 
    3. Remove windows with high IOU (Overlapping Union) scores with the selected window
    4. Put the window into the final set, so it becomes part of the output
    5. Repeat 2
    6. In Harris Corner Detection, you parse thru the corner list, and keep the one corner within any given window. This way, it looks more sparse. [Link to Example](https://github.com/chandnii7/Corner-Detection/blob/main/src/Program_A2_Chandni_Patel.ipynb)

2. YOLO (You Only Look Once) also uses this

### CV2
1. CV2 Harris Corner: ```R=det(M)−k(trace(M))2```, when R<0, one lambda is much larger than the other. when R>0 and R is large, that's a corner.
    - ksize means the size of sobel operator kernel
    - If you need gaussian kernel, use
        ```python
        def get_gaussian_kernel(size:int): 
            """
            size needs to be odd
            We're not sure the padding rule of cv2.GaussianBlur - Technically applying the identity image with 
            the same kernel size should yield the Kernel, But it doesn't
            """
            #identity image here
            image = np.zeros((size+2, size+2))
            image[int(size/2) + 1, int(size/2) + 1] = 1
            kernel = cv2.GaussianBlur(image, (size, size), 0)[1:1+size, 1:1+size]
            return kernel
          ```
    - copy an image: ```output_img = cv2.cvtColor(input_img.copy(), cv2.COLOR_GRAY2RGB)```
    - reverse an array on a single dimension: 
        ```python
        arr = np.array([1,2,3,4])
        arr[::-1]
        ```
2. Error: 
    - ```Unsupported combination of source format (=4), and buffer format (=5) in function 'getLinearRowFilter'``` means the input type needs to be changed (e.g., int -> float)


========================================================================
## Edge Detectors
========================================================================
1. First Order Edge Detector - why kernel works
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/133306826-08810406-ceed-4b5c-8353-de6685446cc5.jpeg" height="600" width="width"/>
    </p>

      - When the gradient exceeds an amount, we get a smear.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133316220-c399db8d-53e6-4b05-86fe-0b59f89e6554.JPEG" height="200" width="width"/>
        </p>

2. Second Order Edge Detector gives a clear location of the edge, instead of a smear from first order. We need to find zero-crossing
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/133315412-f91b3aca-11fb-4635-9457-f0dd30683318.jpeg" height="400" width="width"/>
    </p>

    - Effect of first order edge detector and second order
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133315434-0ff4ba01-8998-4413-9f1a-9a26222b613c.png" height="400" width="width"/>
        </p>

    - How to find Zero Crossing, and Laplacian Detector
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133316221-3b2cc542-1fb2-4ca5-b828-81d78ea74186.JPEG" height="900" width="width"/>
        </p>

    - Discrete form of Laplacian
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133316223-098a9014-05a8-4ee1-bfb2-c6937cea3239.JPEG" height="600" width="width"/>
        </p>

    - LoG Laplacian of Gaussian - we need to smooth the image first, since LoG is sensitive to noise!
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133329795-e8d25365-ee04-459c-87f4-0204127d14ca.JPEG" height="600" width="width"/>
        </p>

    - 3 ways to get Kernel
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133329800-2ed83016-54a9-4c3b-af88-bc1a43b85c3d.JPEG" height="500" width="width"/>
        </p>

    - DoG is simply an approximation of LoG
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133329802-dbed4ef0-f01a-4cf5-9961-902b90ac566b.JPEG" height="400" width="width"/>
        </p>

    - DoG, LoG can be used for detecting blobs (size similar to the kernel): LoG itself looks like a blob. When it's convoluting/cross-correlating with another blob, it will get a local maxima. Of course, there should be a halo around the blob, which comes from the impulse response. A dark blob will yield local maxima, A light-colored blob yields local minima
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133330202-b1138f2f-c981-4d1e-87be-7d546b6e41a4.png" height="400" width="width"/>
        </p>

    - Effect of LoG in Blob Detection
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133330214-5f8b7242-d273-4385-95b1-68864469a2c0.png" height="400" width="width"/>
        </p>

2. Resources:
    - [Implementation of Harris-Laplace feature detector](https://github.com/sadimanna/computer_vision/blob/master/harrisFunctions/harrisLaplace.m)

========================================================================
## Harris - Laplacian
========================================================================
1. get some Gaussian Pyramid  (Gaussian-blurred images with different sigmas), then the LoG Pyramid
    1. get subsampling images: gaussian blur, then downsample (every other row, cln)
    2. Expand the image, insert every other row and cln with zeros
        <p align="center">
        <img src="https://user-images.githubusercontent.com/77752418/134727738-824e422d-5917-46bf-8f21-b1bd91be1747.png" height="400" width="width"/>
        </p>

    3. In the expanded image, do gaussian blur to reduce high frequencies. 2,3 are ```cv2.pyrup```. 
        - why this work? gaussian is actually interpolating. Its effect is approximately gaussian blurring on the original image

2. Find Harris Corners on each image.
    - Note: skip the harris corners's own smoothing
3. Non-Maximal Suppression
4. On the LoG pyramid, find the extremas compare against its 8 neighbors, 9 upper and lower neighbors.
    - use LoG on scale space, even tho it detects blobness, is it gives the most consistent presentation of features.
    - Subpixel level? 
    - do we need multiple GP for HL (yes, but just on the neighboring scales, so we can have three octaves, each octave has one interval, and use the middle octave for comparison)
5. represent the features in circles: r=sqrt(2)*sigma

### Gaussian Pyramid
1. Base image of one octave is 1/4 size of the previous one. 
    - Of course, Gaussian Blurring should be applied **BEFORE** subsampling, to reduce the high frequency noise. 
    - Gaussian Blur's sigma is 2 times larger

2. Within an octave, there're k intervals. Size is the same, sigma = 2^(n/k)
    - in openCV, the default kernel is this: whose sigma is between (1, sqrt(2))

3. LoG is approximated by difference b/w two interval images (with two sigmas). 
    - **LoG** is a high pass filter, so we can see edges. 
### Resources
1. [Harris-Laplace Detection](https://www.cse.unr.edu/~bebis/CS485/ProgAss/p3.pdf)

========================================================================
## SIFT
========================================================================
1. effect - can find feature matches
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/133818973-047ca854-4b02-47b3-92b0-093be8c12fec.png" height="400" width="width"/>
    </p>

    - Overview: step 2 and step 3 can be replaced by Harris Laplace

2. Scale-Invariant Extrema Detection
    - just on neighboring DoGs, find local extremas in its neighbors.

3. Keypoint Localization
    - second order approximation for localization?

4. Orientation Assignment
    - find the most dominant direction in a local feature region:
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133826609-6fb64f95-7499-4770-a0d4-9da86ef1055f.png" height="300" width="width"/>
        </p>

    - rotate all image gradients within the region
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/133826611-98a0b30b-2c6e-424a-817a-97303a89e72e.png" height="400" width="width"/>
        </p>


5. Descriptor
    - each region is 4x4 pixels, each pixel has 8 directions, so there are 16x8 bins in the descriptor, each value is the magnitude * gaussian window function
    - high magnitudes will be clipped, then normalize the descriptor?

### Sub-Pixel Localization 
1. Motivation
    - LoG has zero for edges, has a minima for a matching blob 
        <p align="center">
        <img src="https://miro.medium.com/max/700/1*Li6T7E-NB4CrcamoadfqUQ.png" height="400" width="width"/>
        </p>

    - But LoG response decays, as sigma increases 
        <p align="center">
        <img src="https://miro.medium.com/max/700/1*7eIi6OB6XYuXXKrBJvZ0fg.png" height="200" width="width"/>
        </p>

    - Because the gradient of gaussian becomes smaller as sigma increases
        <p align="center">
        <img src="https://miro.medium.com/max/700/1*7FQKZ6au20qO2pFm3Ej31Q.png" height="400" width="width"/>
        </p>

    - The laplacian has sigma<sup>2</sup> in it, so we need to multiply it by sigma<sup>2</sup>? Called Scale Normalization

    - [Explanation](https://towardsdatascience.com/sift-scale-invariant-feature-transform-c7233dc60f37)

    - **so comparing the corresponding keypoints on different LoGs is not as stable as this interpolation method, Lowe explained**
        - [Original Paper](https://people.eecs.berkeley.edu/~malik/cs294/lowe-ijcv04.pdf)

2. Method: Find keypoints in the z=(x, y, sigma) space, by approximating the D(z), then finding Derivative = 0 points.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/135307493-90ce993e-3588-4c1a-9f57-6e79fdcea976.jpeg" height="800" width="width"/>
    </p>

### Resources
1. [sift implementation](https://github.com/rmislam/PythonSIFT/blob/master/pysift.py)
2. [Nice lecture](https://s18798.pcdn.co/videolab/wp-content/uploads/sites/10258/2019/03/Features_0328.pdf)
3. on Subpixel: 
    - [good intro](https://mi.eng.cam.ac.uk/~cipolla/lectures/PartIB/IB-SIFT-extra-material.pdf). Note the formula of D might be wrong
    - [good short question](https://stackoverflow.com/questions/9532415/sift-taylor-expansion-working-out-subpixel-locations)

========================================================================
## HoG
========================================================================
<p align="center">
<img src="https://user-images.githubusercontent.com/77752418/135307485-be4ae48e-c77e-4daf-a399-6feb4f336ae0.jpeg" height="800" width="width"/>
</p>

========================================================================
## Fitting and Alignment
========================================================================
1. Given **two images of the same scene, let's find the transformation between the two images that gives us the best matching features**

2. Transforms:
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136248322-0f06caf5-8e75-45d3-b462-ae1d16cf4ad3.jpeg" height="400" width="width"/>
    </p>

    - All these are "affine transforms": translation, rotation, shear, and scaling. Because it can be written as follows: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136248504-b3ec75e9-f077-4727-9996-9f533dd171d9.jpeg" height="400" width="width"/>
        </p>

    - Affine transformations: 
        1. Parallel lines remain parallel
        2. Line mapping are the same
        3. Ratios remain the same
    
    - in 2D, rotation has 2 dof, affine is ```1+2+3``` (translation, rotation, scaling, shearing, aspect). Homography is a projective transform. 8 dof. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136710137-6cd0cc69-97fb-4756-a966-917c42d1631a.png" height="200" width="width"/>
        </p>

========================================================================
## ORB Features (Oriented FAST and Rotated BRIEF)

### Principle
[Paper - ORB: an efficient alternative to SIFT or SURF](https://gaoyichao.com/Xiaotu//papers/2011%20-%20ORB%20an%20efficient%20alternative%20to%20SIFT%20or%20SURF%20-%20Rublee%20et%20al.pdf)
    - By Rublee, Gary Bradski, et al. Willow Garage

<p align="center">
<img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/90f44985-6c87-4a1d-8663-462b74e4b651" height="300" width="width"/>
</p>


1. Fast Feature Identification
    1. Find a pixel. Draw a circle with a radius of 3 pixels (16 pixels)
    2. If you can find more than N consecutive pixels with an intensity greater than T, then this pixel is a keypoint.
        - N=12 is FAST-12. For that, you can check pixel 1,5,9,13 to rule out.
    3. Repeat this on other pixels
    4. Apply non-maximal suppresion to avoid keypoint clustering

2. Orientation Identification (Not in Fast)
    - Compute the image moments, then the intensity centroid. Using the center of the 3x3 patch as the origin $O$
        $$
        m_{pq} = \sum_{x,y} x^{p} y^{q} I(x,y)
        \\
        C = [\frac{m_{10}}{m_{00}}, \frac{m_{01}}{m_{00}}]
        $$
        - So, $x, y \in [-3, 3]$ for the entire image patch. $p, q \in [0,1]$ for the zeroth and first order image moments.
    - Calculate orientation of $\vec{OC}$ using **the quadrant-aware** atan2
        $$
        \theta = atan2 (m_{01}, m_{10})
        $$
3. Represent the descriptor in steered BRIEF
    - Pre-select 256 pairs of pixels. 
    - Steer the descriptor. From the "normalized image" to the rotated one (the patch we have):
        $$
        S = R(\theta)[x_1,y_1; ... x_n, y_n]
        $$
    - Compare their intensities. If $I(p1) > I(p2)$ then you get a 1, else 0. Put it in a 256-bit array
4. Repeat the same process in an image pyramid for scale invariance. This is needed because some features are not ORB features anymore if you zoom in/out.

- Example C++ Application (OpenCV)

### Fast Library For Approximate Nearest Neighbor (FLANN)

There are two potentially parallel ways to find an approximate nearest neighbor, when **number of dimensions is high**. The traditional KD Tree search will degrade largerly in that situation. This is an alternative is called LSH (Locality Sensitive Hashing), also a probablility datastructure for finding an approximate nearest neighbor
    - Need to specify a precision. 

1. Randomized KD Tree. 
    - Find D number of dimensions with the highest variances. 
    - Each randomized KD tree has a randomly selected number of dimensions among these D dimensions, or split points. 
    - One can instantiate multiple randomized KD tree so each tree has a suboptimal tree. You can search them in parallel, too. 
    - Termination condition: if a pre-determined number of nodes are visited. (Precision?)

2. K means trees:
    - There are multiple levels. Each level has K clusters. 
    - Search: have a priority queue. Everytime you go to a level, add other branches to this priority queue.
    - If a pre-determined number of nodes are visited

3. Use Lowe's ratio to filter out good matches, if `(first_neighbor_hamming_dist)/(second_neighbor_hamming_dist) < 0.7`

========================================================================
## RANSAC - random sample consensus
========================================================================
1. Main Idea: 
    1. Draw ```N``` sets, each set has ```s``` points
    2. Come up with a propose transform
    3. Apply the transform, see how many point are within a threshold ```D``` from the model. They are called inliers. 
        - Points outside this threshold are called outliers
    4. If there're enough inliers, 
        - if the inlier ratio is rly high, then terminate 
        - else, refit from 2. 

2. ```N, s, e```
    - ```s=1``` for a line, ```s=3``` for affine, ```s=4``` for Homography
    - ```N```: depends on ```e```, probability of outliers of the best-fitting model. we solve for N, by setting K = 99%. Below is the probability of **at least one set is good**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136708536-22ef6415-0777-4c95-bcbd-87d4d0e63e78.jpeg" height="300" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136708551-fa49dd17-3995-49b8-b286-e6e1cd07a3b5.png" height="100" width="width"/>
        </p>
    - You can set e to a fixed value to begin with, but you can do "adaptive e" as well: 
        1. Assume e = 1
        2. Find the first trasformation, find ```e' = outliers/total```
        3. if ```e' < e``` , update e. 
        4. ```N=N+1``` and Repeat

3. ```D```: Using "half normal distribution" 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136709938-f1f61b1d-a6b7-44c4-80d9-30105a747fdc.jpeg" height="300" width="width"/>
    </p>

4. After RANSAC, take the set of inliers of the best fitting model, then use least square to finalize the model. use the move the line up and down one more time, using Least Squares

5. Great things about RANSAC, 
    1. Is the percentage of outliers remain pretty low
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136719331-7b4876f2-f9f7-46ab-8262-60d97414eeaf.png" height="400" width="width"/>
        </p>

    2. N has nothing to do with the number of putative matches (the candidates)

    3. TODO: how to find the desk plane from the objects using RANSAC? **Image Segmentation** 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136722115-87311721-e6d6-495f-9ab4-30d8166897cc.png" height="400" width="width"/>
    </p>

    4. Works well with large number of outliers

    5. Applications: 
        1. Most robot vision problems
        2. Homography 
        3. Fundamental Matrix Estimation

6. Bad things about RANSAC:
    1. Computational time grows a almost exponentially with the # of params. 
    2. Not good for fitting multiple fits. 
    3. REALLY NOT GOOD if your model is not what you think of (a plane, etc.)

### K Means

Example:Given a list of points: `(2,3),(5,4),(3,8),(8,8),(7,2),(6,3)(2,3),(5,4),(3,8),(8,8),(7,2),(6,3)`, with K=2 clusters

1. Randomly pick two centroids: `(2,3)`, `(8, 8)`
2. For each point, compare its distance to each centroid. Get 
    ```
    (2, 3) → Cluster 1
    (5, 4) → Cluster 1
    (3, 8) → Cluster 2
    (8, 8) → Cluster 2
    (7, 2) → Cluster 1
    (6, 3) → Cluster 1
    ```
3. Find new centroids of each centroid, by calculating the new averages:
    ```
    (2+5+7+6)/4,(3+4+2+3)/4=(5,3)
    (3+8)/2,(8+8)/2=(5.5,8)(3+8)/2,(8+8)/2=(5.5,8)
    ```

4. Repeat Assignment. If the result is the same, then the algorithm converges.

There's a chance kmeans could alternate. In that case, need to initialize differently.

### KD tree

1. Example:
    - Insert (7, 2)
    - Insert (5, 4). (x) 5<7, so left of (7,2)
    - Insert (9, 6). (x) 9>7, so right of (7,2)
    - Insert (4, 7). (x) 4<7, so left of (7,2). (y): 7 >4, so right of (5,4)
    ```
             (7, 2)
            /       \
        (5, 4)      (9, 6)
        /    \        /
    (2, 3) (4, 7) (8, 1)
    ```
    - Find the nearest neighbor of (4.7, 7.1)
        1. Find each area's best possible distance:
        <p align="center">
        <img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/00d0f1a9-1d17-4267-b0f9-ea4064443480" height="400" width="width"/>
        <figcaption align="center">Go down the tree, can find each region's best possible distance</figcaption>
        </p>

========================================================================
## Eight Point Algorithm (Longuet-Higgin, 1981)
========================================================================