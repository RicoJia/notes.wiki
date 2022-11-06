========================================================================
## Camera Models 
========================================================================
1. Lens Model
2. Pin Hole Model 
    - we need a small hole to "confine" lights into a single source. Otherwise light from different sources might be casted on the same spots. 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121828598-b091e480-cc85-11eb-86d7-0001c7dde85f.png" height=200 width="width"/>
      <figcaption align="center">caption</figcaption>
      </p>

      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121828599-b1c31180-cc85-11eb-93ec-dfdc608a245d.png" height="200" width="width"/>
      <figcaption align="center">Pin Hole provides a Point Light Source</figcaption>
      </p>

    - image is upside down
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122293598-ca693c80-cebc-11eb-8b51-29e30eab2ba5.jpeg" height="300" width="width"/>
      <figcaption align="center">Two models</figcaption>
      </p>

2. Diffraction: 2 types - when you have an object large enough, or a slit small enough
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/121829044-103cbf80-cc87-11eb-8c19-5c280855f7b7.png" height="200" width="width"/>
    <figcaption align="center">Small Slit will Produce Diffraction</figcaption>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/121829046-10d55600-cc87-11eb-92e2-52338e486ccc.png" height="200" width="width"/>
    <figcaption align="center">Diffraction is a wave will change its direction</figcaption>
    </p>

3. The Pinhole shouldn't be too big (too much light come in), or too small (diffraction, so light will be too spread out)
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/121829195-7590b080-cc87-11eb-8979-66617cef0f9d.png" height="350" width="width"/>
    <figcaption align="center">Pin hole Shouldn't be too big or Too Small</figcaption>
    </p>


### Camera and Images
1. Thin lens rules: 
    1. object's parallel light will travel thru the focal lens, and will intersect its light from the origin
    2. 1/z1 + 1/z0 = 1/f for an object to be in focus
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121830316-62331480-cc8a-11eb-9271-b70066a7c929.jpeg" height="400" width="width"/>
      <figcaption align="center">Lens Model</figcaption>
      </p>

2. Depth of field: the distance between the "closest" and the "furthest" objects that appear sharp on the image. 
    1. The smaller the aperture, the deeper larger DoF. 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839145-1ccd1200-cc9f-11eb-9b51-788c501935a3.png" height="200" width="Depth of Field has to do with Pin Hole Size"/>
      <figcaption align="center">caption</figcaption>
      </p>
      
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839146-1d65a880-cc9f-11eb-8d93-7d8bbe8ab226.png" height="300" width="width"/>
      <figcaption align="center">The effect of Pinhole Size</figcaption>
      </p>

3. Field of View: f, d. 
    - the longer the focal length, the narrower the FOV
      
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839683-3d499c00-cca0-11eb-8faf-22485a5248e1.png" height="200" width="Field of View"/>
      <figcaption align="center">caption</figcaption>
      </p>

4. In real life, images can be distorted
    - correct distortion
    ![Screenshot from 2021-06-13 23-54-43](https://user-images.githubusercontent.com/39393023/121840855-c3ff7880-cca2-11eb-8dbb-bd1a5ec1ed2c.png)
    - light of different wavelength fall on different places
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/121840954-fa3cf800-cca2-11eb-8812-bf16f0141b75.png" height="300" width="width"/>
        </p>

5. Parallel lines: in real world if two lines have a given slope, camera with given orientation, they will end up at the same point **on image plane with zero skew, zero offset**
    - **Human eyes will automatically see something in perspective vision**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/122302110-46688200-cec7-11eb-8b2a-df768d2106a1.jpeg" height="500" width="width"/>
        <figcaption align="center">Parallel Lines Intersect, as long as their slope and camera are given</figcaption>
        </p>

## Computer Vision: Built on Pinhole model 
1. Assume everything is Pinhole Camera: so everything is in focus.

2. Prospective Projection is just 3D world coords to 2D image coords. **However, this mapping may not exactly match what we see, cuz reference system is different**
    - Image reference coords are different
    - k, l are centimeter -> pixel ratios
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122293628-d48b3b00-cebc-11eb-838c-53a7d59c2833.jpeg" height="300" width="width"/>
      <figcaption align="center">Perspective Projection Basic Transform</figcaption>
      </p>

    - Mathematically, to not consider the upside-down image, we place the image plane in Front of the camera (like the symmetry)
### Homogenous Systems
1. Homogenous coords is just in the form (x/w,y/w) -> (x,y,w)
    1. reason why we use homogeneous coords: because```(u,v) = (-d*x/z, -d*y/z)```, ```1/z``` is non-linear transformation.
        - ```(x,y,w)``` in homogeneous coords is ```(x/w, y/w)```, then you can use homogeneous transformation, which uses matrix multiplication.
        - easily converted back to ```(-d*x/z, -d*y/z)```
    2. **There are 5 Intrinsics: focal lengths: fl, fk; 2 offsets; 1 skewness**
    3. P<sup>camera</sup> = KCP<sup>world</sup> = MP<sup>world</sup>
2. Intrinsics
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122294338-8f1b3d80-cebd-11eb-8ea8-5b3252cad385.png" height="350" width="width"/>
    <figcaption align="center">Perspective Projection in Homogenous Transform</figcaption>
    </p>

    - Considering skewness: Angle between x,y axes of image plane. That's due to camera manufacturing error. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/122299297-6c8c2300-cec3-11eb-99ab-69bda82eaa10.jpeg" height="450" width="width"/>
        <figcaption align="center">Skewness in homogenous System</figcaption>
        </p>

3. Extrinsics: 6 - 3 from rotation, 3 from translation
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122302113-4799af00-cec7-11eb-8897-85dbb51ee080.jpeg" height="300" width="width"/>
    <figcaption align="center">Extrinsics: 6 params</figcaption>
    </p>

    - opencv [solvepnp](https://docs.opencv.org/2.4/modules/calib3d/doc/camera_calibration_and_3d_reconstruction.html#bool%20solvePnP(InputArray%20objectPoints,%20InputArray%20imagePoints,%20InputArray%20cameraMatrix,%20InputArray%20distCoeffs,%20OutputArray%20rvec,%20OutputArray%20tvec,%20bool%20useExtrinsicGuess,%20int%20flags)). P3P is just a pure geometry problem. You know: 1. A,B,C's 3D coords (on the same plane), 2. A', B', C' 2D coords. Now you can get 四面体棱长. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/77752418/165020984-9d9db48d-83c3-4dd6-939a-e4845172be37.png" height="300" width="width"/>
        <figcaption align="center">You know AP, BP, CP thru intrinsics</figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/77752418/165020988-fb9ace79-9e3b-4acb-84db-347e24efc4fb.png" height="400" width="width"/>
        <figcaption align="center">Then use 余弦定理 to solve for thetas, then 棱长</figcaption>
        </p>

    1. Transformations: extrinsics: world frame to camera frame; Intrinsics: camera frame to image plane
        - Extrinsics i just a regular SE(3) matrix
    3. alpha, beta are scale factors.

========================================================================
## Calibration 
========================================================================
### Mono Camera Calibration
1. calibrateCamera: no skew param in intrinsics. [Good explanation](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html). **The goal of calibration is to know the 6 extrinsics and 5 intrinsics, and skew params** [从零开始学习「张氏相机标定法」](https://mp.weixin.qq.com/s/48jMBVVEqQp3IR6NpUy2QA)
    - Model: **We don't want to invert the image, so we put the image in front of the cam**
        <p align="center">
        <img src="https://docs.opencv.org/4.x/pinhole_camera_model.png" height="300" width="width"/>
        </p>

    - three frames: world frame, camera frame (at the shutter), and image frame. 
        - world frame -> camera frame
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147513029-9abe06fc-9025-4007-9d7c-fa55e26ed607.png" height="100" width="width"/>
            </p>

        - camera_frame -> image_frame: intrinsics. So if we know world frame, we know its image coord. But we can't go the other way
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147513030-e122029f-5a06-4484-863e-a159bb799edb.png" height="100" width="width"/>
            </p>

            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147513027-0ae6d242-98fd-4abf-afba-b200c982d48d.png" height="100" width="width"/>
            </p>

2. Calibration Derivation Version . 
    1. Homography(单应) describes the relationship between the same scene on two planes. If we assume zw = 0, is the ```world -> (u,v)```. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147690862-fb9f5d49-0cb8-4d4f-b4c3-5b172cc35af4.JPEG" height="300" width="width"/>
        </p>

    2. Homography has 8 free variables, because it's homogenous coordinates, we can have everything times k, and they're still valid! So we can put a constraint (e.g., h33 = 1, or |H| = 1) , and can be solved with at least 4 pairs.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147690865-99983dec-f257-4c8f-a219-aaed6b80e0b6.JPEG" height="400" width="width"/>
        </p>
        
        - SVD (using a different notation)
          <p align="center">
          <img src="https://user-images.githubusercontent.com/39393023/122309167-6736d480-ced3-11eb-806f-6dcf7928dc40.jpeg" height="600" width="width"/>
          <figcaption align="center">Calibration set up and SVD</figcaption>
          </p>

    3. With H solved, we can get two eqns for solving for intrinsics, M. M is a symmetric matrix, so it has 6 variables, and requires 6/2=3 different views. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147690866-e5bd752c-2061-4293-bcce-c900e5e22db6.JPEG" height="600" width="width"/>
        </p>
    
3. How does calibrateCamera really calculate M (intrinsics) and [r1 r2 t] (extrinsics), and k (distorsion)? Using LM Optimiztion 
    - It tries to minimize the total reprojection error
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147775423-53fee81d-f66d-460f-a36a-d16989d4284d.JPEG" height="400" width="width"/>
        </p>

4. Calibration under distortion, [undistorsion](https://codeantenna.com/a/4GFy7ZovEP)
    - Distortion
      <p align="center">
      <img src="https://clickitupanotch.com/wp-content/uploads/2014/06/lens-distortion-graphic.jpg" height="200" width="width"/>
      <figcaption align="center">Distortion</figcaption>
      </p>
    - requires non-linear optimization
    - caused by light being bent more near the edges of a lens. 
    - barrel distortion is "center appears larger than edges"
    - There's also tangential Distortion. 

5. Fish-eye Camera Calibration
    1. Principle: [reading1](https://blog.csdn.net/electech6/article/details/83617892), [reading2](https://blog.csdn.net/feixin620/article/details/93380040)
        1. The image can be thought of as being stretched from normal, (x,y) -> (x'y')
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147857817-7e72d44b-564f-418b-9c4d-cb3e1b7f51c6.png" height="200" width="width"/>
            </p>

        2. x, y are the real camera coords we want to get.  
            <p align="center">
            <img src="https://img-blog.csdnimg.cn/20181101110856444.png?x-oss-process=image/watermark,type_ZmFuZ3poZW5naGVpdGk,shadow_10,text_aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L2VsZWN0ZWNoNg==,size_16,color_FFFFFF,t_70" height="200" width="width"/>
            </p>

        3. Then ```x_dist, y_dist``` become the pixels we see: 
            ```
            u=fx(x_dist+αy_dist)+cx
            v=fy*y_dist+cy
            ```

        4. So we want to get the ```k1, k2, k3...```, and OpenCV uses newton-raphson to optimize the reprojection error (against distorted image). Note in opencv, we just estimate ```k1, k2```

    2. ```cv2.fisheye.calibrate``` provides better estimates of distorsion and intrinsics **IF A CAMERA HAS A WIDE FOV** (regular cameras' distortion won't qualify for that). But here are a few things to think about: 
        1. It's sensitive to the angles of images, so **calibrating each camera individually is a good idea**
        2. ```cv2.calibrate()``` already considers barrel/pillow distortions. However, they don't work well on fish eye cams

    3. ```new_cam_matrix = cv2.fisheye.estimateNewCameraMatrixForUndistortRectify(intrinsics, distortion, img_size)```: get a better intrinsics
    4. ```mapx2, mapy2 = cv2.fisheye.initUndistortRectifyMap(intrinsics, distortion, R (not sure), new_cam_matrix, img_size_after_undistortion)```: transform old img -> new image, map1 for x axis, map2 for y. 
    5. Undistorted and rectified image: 
        ```python
        # img_rectified = cv2.remap(img,    # 畸变的原始图像
        #                           mapx2, mapy2,   # X 坐标和 Y 坐标的映射
        #                           interpolation=cv2.INTER_LINEAR,     # 图像的插值方式
        #                           borderMode=cv2.BORDER_CONSTANT)     # 边界的填充方式
        ```
        - Note: ```undistort()``` 调用了```initUndistortRectifyMap和remap```, but the result is still different

### Stereo Camera Calibration
1. Stereo Camera Calibration
    1. opencv ```stereoCalibrate()```, output
        - R – Output rotation matrix between the 1st and the 2nd camera coordinate systems.
        - T – Output translation vector between the coordinate systems of the cameras.
        - E – Output essential matrix.
        - F – Output fundamental matrix.

2. Run time Disparity Image Generation
    1. Image undistort 
    2. Stereo Rectification: Opencv uses these: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147792907-520db38b-d1c6-4abd-92bd-6f843537a3c9.png" height="300" width="width"/>
        </p>

        1. Right image frame -> left frame (This is ```R```, and we can identify ```T``` as well)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147793091-c0cbe3e9-5625-47d0-a809-9f685baede1d.JPEG" height="400" width="width"/>
            </p>

        2. rotate left frame -> perpendicular to T (this is R_rect)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147793093-befdf527-1369-4652-b0ad-eaec1ecb21be.JPEG" height="300" width="width"/>
            </p>
        
        3. Rotate the right camera by ```R_rect```
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147795088-0cb7e66e-9db1-48cb-8016-562c748308f5.JPEG" height="300" width="width"/>
            </p>

        4. Rotate right camera by R, so we have two camera frames aligned like above
        5. For each left camera point, calculate its position in the rectified image. Also do the same with the right camera
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147795089-ec386f44-8b5f-4290-9033-f5259b1deaca.JPEG" height="400" width="width"/>
            </p>

        6. For the unpopulated pixels in the rectified image, find their position in the original image (otherwise there'd be holes)
    3. Crop 
    4. For each point on the cropped image, do local window search for pixel matching, comparing left image against the right one
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147795403-7942d21b-884e-46f7-b51b-92f2be1d89e9.png" height="400" width="width"/>
        </p>
    5. [Disparity map](https://blog.csdn.net/qq_15295565/article/details/105964662)


### Epipolar Geometry
1. Verged Camera Model, Stereo views = multiple views, and we should find how they're related. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123205705-003f8f80-d480-11eb-9e51-fef60484509e.jpeg" height="450" width="width"/>
    </p>

    - Epipolar line is the **intersection of plane (point and the two optical centers) and the two image planes**
        - When you have parallel camera views, the epipolar lines are parallel, too. 
    - Epipole is **intersection of an image plane and the optical center line.** All epipolar lines will go thru that
        - For parallel camera views, epipoles are infinitely far. 
        - The epipolar lines will look verged (the camera view might be too small to show it though)
    - with known intrinsics, one can know the epipole, then for each point, we can find the corresponding epipolar line on the other screen. 
    - Estimating shape from scene called "shape from X" used to be popular
    - Simple Epipolar geometry **for estimating depth**
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122312866-b46a7480-ceda-11eb-805b-e27c30d10472.jpeg" height="400" width="width"/>
      <figcaption align="center">When two same cameras are parallel, if z is infinite, x2-x1 -> 0</figcaption>
      </p>

2. Point Correspondence: On 2D, points are ambiguous
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122310243-8e8ea100-ced5-11eb-9c4b-4cc3b113ef20.png" height="200" width="width"/>
      <figcaption align="center">Points on the same ray from the ray to the optical center are the same point</figcaption>
      </p>

    1. Assume the same focal length, camera parallel, epipolar lines at the same y position
    2. "soft" constraints on top of the "hard" epipolar constraints: 
        1. Matching pixels should look about the same
        2. There should be at most one matching point 
        3. Points A,B,C from left to right on the left image should be A,B,C from left to right on the right image.
        4. Disparity gradient is limited? Depth should remain the same. 
    3. So, the epipolar lines have the same height in this set up: 
        - Now we use Sum of Squared Difference to calculate the disparity, then find the best match
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123214248-95e11c00-d48c-11eb-9859-93244349f598.png" height="200" width="width"/>
        <figcaption align="center">We take the SSD of a neighborhood, then find the best match</figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123214246-95488580-d48c-11eb-87e8-166330365359.png" height="height" width="400"/>
        <figcaption align="center">The lowest Point is the best match</figcaption>
        </p>
        
        - However, if two cameras have different scaling in intensity, you may get a different neighborhood with the lowest SSD. You can eliminate that using normalized correlation filter? 
    4. Normalized Correlation in Action: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123364819-b9fb3680-d53a-11eb-892a-ac8524e8a155.png" height="300" width="width"/>
        <figcaption align="center">Strong peak right there!</figcaption>
        </p>

        - But there're some "texture-less" patches, where you get good matches all over the place. what do we do? We gotta pick specific features, like the distinctive corners. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123364817-b962a000-d53a-11eb-82e0-873640ccb5af.png" height="300" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

    5. Different scaling is also a problem. 
    6. Occulusion is a problem too. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123365443-e6638280-d53b-11eb-9160-9a04ec022adc.png" height="300" width="width"/>
    <figcaption align="center">You can see an image only partially. </figcaption>
    </p>

    7. Ordering is a problem in this case, and modern stereo system doesn't handle it too well: 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/123365622-3a6e6700-d53c-11eb-8495-839819e7e6d5.png" height="300" width="width"/>
      <figcaption align="center">The fingers are swapped in two views</figcaption>
      </p>

    8. This is called "window-based approach", and you need to tune the window size. Of course, we do this normalized-cross correlation matching pixel by pixel, individually. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123376238-c76eeb80-d54f-11eb-897b-a481cff85a2d.png" height="300" width="width"/>
    <figcaption align="center">Ground Truth: from RGBD camera</figcaption>
    </p>
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123376243-c8a01880-d54f-11eb-9166-3f9272e57848.png" height="300" width="width"/>
    <figcaption align="center">Does ok job</figcaption>
    </p>

    9. More advanced techniques - we don't want to match points individually, we want to find that optimal set. Methods include: scanlines - dynamic programming, or even full 2d grid.
        1. dynamic programming: We have a 2D correspondence graph for two lines. The overall correspondence can be thought of as a path, from right to left. 
            - Diagonal is the 1-1 correspondence, non 1-1 correspondence happens due to occlusion (some pixels visible to the left eye, but not to the right eye), so we're only considering 2 cases here.
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/123382153-38fe6800-d557-11eb-9f5b-bd96b6f158a6.jpeg" height="400" width="width"/>
            <figcaption align="center">The Juicy Part is How to assign Costs</figcaption>
            </p>

            - DP is already better, but there's a shift from line to line. That's because each line doesn't know the other lines.
             <p align="center">
             <img src="https://user-images.githubusercontent.com/39393023/123382457-97c3e180-d557-11eb-8573-7df71e9a33c1.png" height="300" width="width"/>
             <figcaption align="center">DP is already better</figcaption>
             </p>
 
        2. Coherent Stereo on 2D grid: Kind of like Normalized Correlation + penalty on non-smoothness
          - Disparity Image is the difference between the two images. 
          - non-smoothness is measured in a big-neighborhood than a window of interest. We assume that the disparity change within this neighborhood shouldn't be big

3. Essential Matrix and Fundamental Matrix
    - Pixel Frame, relating one frame to another. 3*3 matrix, Rank 2 (because we have an epipolar constraint, which means epipolar lines on each scene will be co-planar), and we use 5 pt algorithm for calibration
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147799176-2d0c3eb8-c7ec-4c65-8ca6-bcf5bfce7eb9.JPEG" height="500" width="width"/>
        </p>
    - Fundamental Matrix: in camera frame. 7 dog, 8 pt algo? 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147799177-855bb335-5136-4d5b-b95a-72e79f0a8855.JPEG" height="400" width="width"/>
            </p>

### Stereo Calibration, SGBM
1. In openCV, we have semi-global block-matching: 
    1. Principle: get speckles (patches), then try to match speckles from one to another. ([SGBM principle](https://blog.csdn.net/u011574296/article/details/87546622))
    2. params ([SGBM, params](https://www.cxybb.com/article/zfjBIT/91436530))
            - minDisparity：最小视差，默认为0。此参数决定左图中的像素点在右图匹配搜索的起点。int 类型
        - numberOfDisparities+ minDisparity
    3. ```reprojectTo3D(depth image, Q)```:
        - ```z = f * baseline / disp```
            <p align="center">
            <img src="https://i.stack.imgur.com/JgW7P.gif" height="100" width="width"/>
            </p>

    4. In Q (perspective transformation matrix) Everything is in homogenous coordinates. [Derivation](https://answers.opencv.org/question/187734/derivation-for-perspective-transformation-matrix-q/)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/148303585-2f5de0ca-d0c5-4349-8e30-79bf1d6af0fc.png" height="200" width="width"/>
        </p>

    5. normalize the image before outputting: ```cv2.normalize(disparity, self.normalized_disparity, alpha=255, beta=0, norm_type=cv2.NORM_MINMAX)```, dst can be anything. can pass None
    6. Speckles: connected area? 

2. Articles: 
    - [Sum of Absolute Differences, SAD](https://cxybb.com/article/liulina603/53302168), trying to match blocks, in a range, find the block in the right image that has the lowest diff in the left
    - [BM Principle](https://www.cxyzjd.com/article/TiffanyXYf/104729483), [Block Matching implementation, BM](https://blog.51cto.com/u_14411234/3099318)
        ```python
        滑窗以图片的像素为中心，从上到下、从左到右依次滑动
        对每一个滑窗：
            对每一个像素都计算出不同视差 d d d对应的SAD
            上述计算完成后，计算出在一个滑窗范围内所有像素对应相同的 d d d时SAD的和
        从中选择使SAD的和最小的视差 d d d
            对最优 d d d进行检验：检验该区域内纹理值是否大于阈值，否则无效；检验最优 d d d是否唯一，否则无效；通过检验则视为当前像素的视差。滑动窗口，重复3-5完成对所有像素的计算。
        ```
    - [Article](https://cxybb.com/article/weixin_39962758/111007416)
    - Characters of Opencv: ```Build look up, space for time```
3. Try to calculate: ```imgl(x,y) <=> imgr(x-d,y)```

4. Challenges of Stereo System
    - Camera Calibrations are wrong, so epipolar lines are wrong
    - Specular Reflection
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123383953-6ba96000-d559-11eb-900e-5a972388a1db.png" height="height" width="width"/>
    <figcaption align="center">Specular Reflection is the perfect reflection that doesn't diffuse here and there</figcaption>
    </p>

    - Cameras are placed too far, so image planes don't have much overlapping
    - Textureless Surfaces
    - Occulusions


## Aruco Markers
1. Aruco Markers [Reading Materials](https://www.cnblogs.com/yilangUAV/p/14436171.html)
    - Charuco is better
    - Detect Markers 
        1. AdaptiveThreshold (OTSU)
        2. Shape Detection (perimeter, polygon...)
            - use down-sampled images to detect segments, and if there's another segment close to the end of the segment, then it's a child
            - DFS, depth first search. Depth ==4, you should get the same square
        3. Extract bits 
            - Using homography to project (u,v) -> image plane
            - If a pixel > threshold, then it's 1. else 0. 
        4. Find the bits in the dictionary
            - the code must be robust to rotation

2. April Tags
    1. QR code 
    2. smaller payload, better accuracy

## Onboarding Box, 3D modelling
1. talk with Jack: onboarding box 3D modelling, with 5 cameras around 
    1. Take picture, put the item in, take another picture. masking using different lights (red, green for different retroreflective lights, like green backdrop for filming, then do a subtraction bw the before and after image) to find the area 
    2. Shape detection: get the top camera view of the item, detect the shape of the item (box, or sylinder) 
    3. For the shape of the item, we want to know its size and location (x,y of the center, and size (height, radius))
        - for 2 faces of the item (5 cams for 5 faces), we sample a grid from the masked image. (so each camera view will have different angles right? occlusions?). ```pytorch.grid_sampling()```
        - Take the difference between the two views. 
        - Optimize on the size and location params using gradient descent, using the difference as the cost function (where is the code for this?)
        - fuse the images together, and the brightest part is the top
        - find the brightest part, then do cv2.fitrectangle. see if you can get a small error
    4. project the item to each surface, then visualize in meshlab/open3d as mesh object

## Head-Arm Calibration
1. Preparation
![](https://pictshare.net/lqvshd.jpg)
2. Eye-in-hand
![](https://pictshare.net/ugqma4.jpg)
3. Eye to hand is also Ax = xB solver!
![](https://pictshare.net/p3gwhc.jpg)
    - **Important note**: Our notation, Transform(A->B) is "in A, where is B", which is ROS's parent frame vs child frame. In openCV, they refer Transform(A->B) to the transform we need to applyto the coordinates of a point in A, so we get the point's coordinates in B. That's ROS's source frame and target frame. So it's Transform(B->A) in our notation. Therefore, their X is our X<sup>-1</sup>. 
        ![](https://pictshare.net/3izytq.png)
        - So we have below mapping: 
        ```
        gTb =  T_gripper_base
        bTc = T_base_camera
        cTt = T_camera_board
        X = X^(-1)
        ```
        - ```CALIB_HAND_EYE_DANIILIDIS``` is recommended
    - rvec in openCV is actually ```rotation * theta```, [see here](https://docs.opencv.org/2.4/modules/calib3d/doc/camera_calibration_and_3d_reconstruction.html#rodrigues)

