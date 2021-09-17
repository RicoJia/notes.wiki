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
