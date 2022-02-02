========================================================================
## OpenCV
========================================================================
1. Contour is joining continuous pts. Find contour also returns hirarchy (each contour obj has a label, this hierarchy returns which contour is the parent of which (parent enclosed child). )
    - Contour always needs 1. grayscale 2. thresholding/canny edge, so only interesting stuff will be preserved, with the same intensity value. 
    - Contour algo always finds edges.

2. findChessboardCorners. [More in-depth explanation](https://blog.csdn.net/guo1988kui/article/details/79273282)
    - binarization (OTSU), it's adaptive and can adapt to uneven lighting 
        - try different params here
        - will draw a white rectangle
    - dilate the image (white are larger), so we get black polygons
        - try different params here
    - check if each polygon has 4 vertices. Then use respect ratio, area to find squares
    - Then take 4 squares in 田 as a big square (so there're two black squares intersecting), then its center will be the corner point
        - **If there're PRECISELY the specified number of corner points**, we will get the checkboard
    - ```cornerSubPix``` finds the exact corner in a small neighborhood

3. ```cv.imshow()``` works with uint8. Converting to ```uint8```: 
    ```python
    img = np.uint8(img)
    ```

4. convexHull and get the 2D mask, then apply on RGB image
    ```python
    hull = cv2.convexHull(np.array(vertices))
    mask = np.zeros(image.shape[:2], dtype="uint8")
    cv2.fillPoly(mask, pts=[hull], color=[255,255,255])
    image = cv2.bitwise_and(image, image, mask = mask)
    ```


5. ```R Tree``` provides good query result, TODO (R\* Tree)
    - [link](https://cdmana.com/2020/12/20201204225435453p.html)

========================================================================
## Common Functions 
========================================================================
1. line, show img
    ```python
    image = cv2.imread(path)
    window_name = 'Image'
    start_point = (0, 0)
    end_point = (250, 250)
    color = (0, 255, 0)
    thickness = 9
    image = cv2.line(image, start_point, end_point, color, thickness)
    cv2.imshow(window_name, image)

    # Safeway to draw circle
    cv2.circle(noisy_human_figures, tuple(np.uint8(coords)), 1, color = (0, 255, 255), thickness=2)

    # Show Image. Trap: need [::-1] to revert a numpy array. 
    # .T doesn't do anything to array
    image(tuple(np_array_index[::-1].astype(int)))
    ```

3. Check for collision on 8-connected bresenham line
    ```python
    def collide_line(self,start,end):
        img = np.zeros((self._height,self._width))
        img = cv2.line(img,start,end,1,1)
        intersection = np.logical_and( self._map, img)
        if np.count_nonzero(intersection)==0:  # No collision
            return False
        else:  #Collision
            return True
    ```

