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
