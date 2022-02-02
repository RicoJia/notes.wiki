========================================================================
## Pudb
========================================================================
1. pudb for multiple processes
    - ```esc esc up``` to close window
    - set break point another file
    - ```c-p```: preferences
    - to quit: 
2. last command in command window: ctrl-n, p 

========================================================================
## Numpy
========================================================================
### Math Formulas
1. linalg can be applied using broadcasting
    ```python
    dists = np.linalg.norm(np.array(some_2d_list)[:2] - pos, ord=None, axis=1)
    ```

### numpy array
1. dimensions:
    ```python
    import numpy as np
    arr = np.array([1,2,3,4])
    print(arr.shape)    #see (4,)
    print(arr.ndim)     #see 1
    ```
    - **ndim a smart way, because arr doesn't necessarily have a row number**, int type
    - ```np.empty([2])``` has two random values

2. c-contiguous array: array's rows are contiguous. f-contiguous (fortran) is columns are contiguous.

3. stride: number of bytes per dimension in 3D array, (bytes_per_page, bytes_per_row, bytes_per_item).

4. Numpy broadcasting: two different shaped arrays may be added together, if the last dimension matches? 
    ```python
   [1,2,3] + 
   [
     [0,1,2],
     [2,3,4]
   ]    // each row is added by [1,2,3]

    # or scalar
    [1,2,3] + 5
    ```
5. vectorized functions is to apply the function on each element of the array. 

6. data type: 
    - convert np array to int: .astype(np.int)

7. numpy axes: by default, 1d is a **column vector**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/134218473-e0388eec-25ea-4a68-8578-756e9fb89882.jpeg" height="200" width="width"/>
    </p>
    
    - note: rgb like [X,Y,3] cannot do frame multiplication directly, because you can only multiply [3,] array with it.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130526518-afb3589d-8636-4687-b23c-cbfd25f6ccc3.jpeg" height="200" width="width"/>
    </p>

8. ```np.clip()``` is slow because it returns a copy of an array. Alternative: ```np.core.umath.clip``` faster

9. indexing
    - Boolean indexing: shows only indices with True. **Not applicable to list**
        ```python
        arr = np.ones((4,3))
        arr[[True,False, False, False]] # shows first row. Different than arr[[1,0,0,0]], which shows [row1; row0; row0; row0]
        ```
    - Create np mask: 
        ```python
        foo = np.array([[3, 9, 7]])
        foo == 3
        # see 
        ## [[ True False False]]
        
        foo *= np.NINF
        np.isinf(foo)
        ```
    - ```np.any(axis)```: returns True any element along the axis has element true.

10. stacking: 
    ```python
    arr1 = np.array([1,2,3])
    np.stack((arr1, arr2), axis=-1) #[1, 1], [2,2], [3,3]
    ```

### numpy matrix
1. transpose: ```arr.transpose()```

2. ```np.zeros((row_num, cln_num))``` - **default is float, need np.zeros((row_num, cln_num), dtype=int)** so no distorted colors.

3. ```max_dim = np.max([3, img.ndim])``` works on a whole array

4. ```mat1 * mat 2``` applies element-wise multiplication

5. ```np.flip(mat, axis=0)```

6. ```np.zeros_like(arr)```: returns an all zero arr with the same shape as arr

7. ```np.unravel_index(indices, shape)```: convert index in a linear array, into that in an n-d array, specified in (shape)
    ```python
    np.unravel_index(6, (3, 4))
    (1, 2)  #(1,2) is the index for 6 in a (3,4) array

    np.unravel_index([2,3], (3,4))
    (array([0, 0]), array([2, 3]))    #actually it's (0,2), (0,3)
    ```
8. ```np.where(cond, arr1, arr2)```
    - if arr1 meets cond, output arr1, else output arr2
        ```python
        a = np.array([[0, 1, 2],
                      [0, 2, 4],
                      [0, 3, 6]])
        np.where(a<4, a, -1)
        array([[ 0,  1,  2],
               [ 0,  2, -1],
               [ 0,  3, -1]])
        ```
    - return x, y idex of elements that meet certain criteria: 
        ```python
        x_idx, y_idx = np.where(a!=0)
        ```
9. meshgrid: 
    ```python
    np.mgrid[0:5, 0:1]
    array([[[0],
            [1],
            [2],
            [3],
            [4]],

           [[0],
            [0],
            [0],
            [0],
            [0]]])
    
    np.mgrid[0:5, 0:2]
    array([[[0, 0],
            [1, 1],
            [2, 2],
            [3, 3],
            [4, 4]],

           [[0, 1],
            [0, 1],
            [0, 1],
            [0, 1],
            [0, 1]]])
    ```
    - This works on 1d array ```np.array.reshape (new_row, new_cln)``` 

10. ```np.array.squeeze()```: remove axis with length 1
   ```python
    arr = np.array([[1,2,3]])
    arr.squeeze()
    # np.array([1,2,3])
    # will not be in effect if no axis is of length 1.
   ``` 

11. ```np.dot()```: dot product of 2 vectors

### Misc Tool Functions
1. ```np.argsort``` sorts along an axis (ascending order), and return the indices
    ```python
    arr = np.array([4,2,3,1])
    np.argsort(arr) # see array([3, 1, 2, 0])
    ```
    - if you want descending order, use ```np.flip()```
    - np.flipud():axis 0; ```np.fliplr()``` axis 1

2. ```np.argmin(arr)```: returns the index of the smallest element

========================================================================
## Zip file
========================================================================
1. ```AttributeError: module 'zipfile' has no attribute 'open'```: type in module name: ```zip_file``` instead of ```zipfile```

========================================================================
## Sympy
========================================================================
1. ```sym.collect(J_dot, T)```, collect all terms together

========================================================================
## Autopep8
========================================================================
1. reformatting using: autopep8
    ```python
    pip3 install --upgrade autopep8
    autopep8 --in-place --aggressive --aggressive
    ```

========================================================================
## PIL
========================================================================
1. from RGB values to JPEG
    ```python
    pil_img = Image.fromarray(np_image, 'RGB')
    pil_img.thumbnail((800, 800))
    pil_img.save(buf, format="JPEG", quality=35)
    ```

========================================================================
## Matplotlib
========================================================================
1. basic
    ```python
    import matplotlib.pyplot as plt
    ```
2. liveshow plt: 
    ```python
    from matplotlib import pyplot as plt
    plt.imshow(frame, "gray")
    plt.pause(0.05)
    ```
========================================================================
## OpenCV
========================================================================
### Display & Transportation
1. cv2 stores images as BGR, not RGB, so imshow is BGR too
    - ```plt.show()``` works with **uint8**, so you need to declare uint8: ```np.array([1,2,3], dtype=uint8)```
    - ```plt.imshow(cmap='gray')``` may not even show an image whose rgb is in [0, 54], with, or without (vmin=0, vmax=54)
    - use this: 
        ```python
        cv2.imshow(np_image)
        cv2.waitKey(0)  #in milliseconds
        ```

2. ```cv2.imencode('.jpg', px_data, )[1].tofile(path)```
    - will compress jpg into serialized data, then return it as a buffer
    - e.g, [nice explanation](https://programmer.group/opencv-python-cv2.imdecode-and-cv2.imencode-picture-decoding-and-coding.html)
        ```python
        img = cv2.imread('0122.jpg')
        # '.jpg'means that the img of the current picture is encoded in jpg format, and the result of encoding in different formats is different.
        img_encode = cv2.imencode('.jpg', img)[1]
        # imgg = cv2.imencode('.png', img)
        data_encode = np.array(img_encode)
        ```

### Image Processing 
1. ```cv2.LUT()``` transform images into temperature like heatmap. The mapping is defined in lUT, in 256x1 color map
    ```python
    self.contrast_lut = (255 / (1 + np.exp(-self.sigmoid_k * ((np.arange(256, dtype=np.float) / 255) - self.sigmoid_x0)))).astype(np.uint8)
    img = cv2.LUT(img, self.contrast_lut)
    ```
    - Question: what does this lookup look like

2. **!** mask 
    ```python
    arr = np.random.rand(2,3)
    print(arr)
    #
    array([[0.4192568 , 0.33547827, 0.2593966 ],
       [0.75236428, 0.66663206, 0.9399448 ]])

    mask = arr > arr.min()
    print(mask)
    # Show mask
    array([[ True,  True, False],
       [ True,  True,  True]])

    # get the true ones
    arr[mask]
    # array([0.4192568 , 0.33547827, 0.75236428, 0.66663206, 0.9399448 ])
    ```
    - mask in a range: ```mask = np.logical_and((arr > arr.min()), (arr < arr.max()))```

### Shape
1. ```cv.rectangle``` doesn't care about the bounds

2. draw circles
    ```
    cv2.circle(image, tuple(uv), int(0.5 * det.size * self.pixels_per_meter), color=(0, 0, 255), thickness=2)
    #or 
    im_with_keypoints = cv2.drawKeypoints(im, keypoints, np.array([]), (0,0,255), cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)```

3. rectangles: 
    - smallest enclosing rectangle: ```(center(x,y), (width, height), angle_of_rotation) = cv2.minAreaRect(points)```
        - **Rotated rectangle is: RotatedRect initializer format is (center, size, angle).**
    - check intersection of two rotated rectangles: ```r1 = cv2.rotatedRectangleIntersection(rect1, rect2)```

### Blur and Morphology
1. gradient_img = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel)
    - this is the difference b/w erosion and dilation
        <p align="center">
        <img src="https://opencv24-python-tutorials.readthedocs.io/en/latest/_images/gradient.png" height="400" width="width"/>
        </p>

2. blur: ```im2, contour, hier = cv2.findContours(bin_img, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)```

3. ```cv2.adaptiveThreshold(src, dst, 125, Imgproc.ADAPTIVE_THRESH_MEAN_C, Imgproc.THRESH_BINARY, 11, 12)```. [Link](https://www.tutorialspoint.com/opencv/opencv_adaptive_threshold.htm)
    - thresholding is to set intensity to 0 if its value doesn't meet a certain threshold. This function will set its threshold value in each neighborhood
    - ADAPTIVE_THRESH_MEAN_C is the ```adaptiveMethod```, so anything lower than the mean in the neighborhood is set to 0
    - 11 is the blocksize

4. ```cv2.subtract``` - performs clipping, i.e., 0 for negative values. ```np.subtract``` does not.

### Detection
1. blob detection [source code](https://github.com/opencv/opencv/blob/master/modules/features2d/src/blobdetector.cpp)
    - ```self.blob_detector = cv2.SimpleBlobDetector_create(params)```: will have different images for each intensity threshold. Each keypoint (center, radius), will never have a circular blob fully enclosed in another circle.

### Utils
1. trackbar for tuning
    ```python
    class Obj:
        def __init__(self): 
            # for disparity img
            self.window_size = 15
            self.speckleRange = 22

        def update(self, val=0):
            self.window_size = int(cv2.getTrackbarPos('window_size', 'disparity'))
            self.speckleRange = int(cv2.getTrackbarPos('speckleRange', 'disparity'))

    cv2.namedWindow('disparity')
    cv2.createTrackbar('speckleRange', 'disparity', depth_estimator.speckleRange, 50, depth_estimator.update)
    cv2.createTrackbar('window_size', 'disparity', depth_estimator.window_size, 21, depth_estimator.update)
    ```
========================================================================
## boto3
========================================================================
1. ```boto3``` is for uploading to AWS

========================================================================
## Numpy
========================================================================
1. Round numbers: 
    - ```np.round(np_array, decimal_places)```
    - ```round(num, digits_after_decimal_point)```
        ```python
        round(4.567, 2) #4.57
        ```
========================================================================
## Sklearn
========================================================================
1. distance_cost_matrix = pairwise_distances(track_pos, det_pos)
    ```
    array([[1., 1.],
       [2., 2.],
       [2., 2.]])

    array2([[1., 1.],
           [1., 1.],
           [1., 1.],
           [1., 1.],
           [1., 1.]])
    # number of features should be the same
    # returns the distance b/w each sample in 1 and 2

    pairwise_distances(arr1,arr2)
    array([[0.        , 0.        , 0.        , 0.        , 0.        ],
           [1.41421356, 1.41421356, 1.41421356, 1.41421356, 1.41421356],
           [1.41421356, 1.41421356, 1.41421356, 1.41421356, 1.41421356]])
    ```

### Pandas
1. dataframe
- ```track_eval_df.to_csv(OUTPUT_LOCATION, index=False)```

========================================================================
## Common Functions 
========================================================================
1. Distance
    ```python
    math.hypot(p2[0]-p1[0],p2[1]-p1[1], ....)    #hypotenuse
    np.linalg.norm(p2-p1)
    ```

2. Basic Loop and for 
    ```python
    if 10000 <= number <= 30000:
        for j, c in ((0, dx >= 0), (1, dx < 0)):
            print(j, " ", c)
        => 
        j = 0, c = False
        j = 1, c = True
        ...
    ```

3. heapq
    ```python
    import heapq
    li = [5, 7, 9, 1, 3]
    heapq.heapify(li)
    heapq.heappush(li,4)
    print (heapq.heappop(li))
    ```

4. random number 
    ```python
    s = np.array([0,0])
    e = np.array([10,10])
    np.random.uniform(s,e)  #float
    np.random.uniform(s,e).astype(int) #int

    # multiple times: 
    #Return random floats in the half-open interval [0.0, 1.0).
    5 * np.random.random_sample((3, 2)) - 5
    # array([[-3.99149989, -0.52338984], # random
           [-2.99091858, -0.79479508],
           [-1.23204345, -1.75224494]])
    ```

5. Dictionary
    ```python
    # using np array as a key in dictionary, have to use to_bytes
    my_dict[my_array.tobytes()] = None
    arr = np.frombuffer(k, dtype=)
    ```

6. np array
    ```python
    #copy an array 
    arr2 = np.copy(arr)

    # Count non zeros: 
    num = np.count_nonzero(arr)

    # array indexing using another array
    a = np.array([1,1])
    arr = np.eye(3)
    arr[tuple(a.astype(int))]       #see 1
    ```

7. List 
    ```python
    # None in list
    ls = [1, None]
    if None in ls:
        print("lol")
    ```

8. KD tree 
    ```python
    from sklearn.neighbors import KDTree
    ```
