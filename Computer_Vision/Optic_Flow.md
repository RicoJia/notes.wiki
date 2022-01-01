========================================================================
## Motion Estimation Across Multiple Frames
========================================================================
1. Feature Based 
    - When motion is big and easy to capture

2. Direct, Dense Methods: on pixel level, for smooth motions. 
    - Motion Field is motions in the Physical World 
    - Optic Flow: find pixel correspondences, Assumption1: **Same Color**, Assumption 2: **nearby pixels**

3. Now ppl like to get features for long range, and dense methods (gradient) for short term motion estimation

========================================================================
## Optic Flow: 
========================================================================
1. Brightness Constancy: **Assumption3: small motion, less than a pixel**. Therefore, we have the **same gradient at one pixel,** ```Ix(t+1) = Ix(t)```. Also, the same pixel will traverse to a nearby one, ```I(x+u, y+v, t+1)```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136819777-d5f3aed1-2f78-462c-a8f0-b0852850feae.jpeg" height="500" width="width"/>
    </p>

2. Aperture Problem: we can only determine the component along the image gradient direction
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136819781-422c4b96-42b4-4555-bc9a-09167617fa08.jpeg" height="200" width="width"/>
    </p>

3. To solve this problem, one way is to minimize an error term. It's called "smooth optic flow"
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/136820110-13113574-4749-4a11-bb76-11d9c17aeec4.jpeg" height="500" width="width"/>
    </p>

4. Another way is Lucas-Kanade. 
    1. It's to enforce local constraints, by assuming in a window, motion (u,v) is the same. Say in a 5x5 window, you get 25 equations. Then, use (vertical) least squares for this.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136995745-aa54c4f7-2ae7-4d30-a3fd-8ce0ab3a67b0.JPEG" height="400" width="width"/>
        </p>

    2. In u-v space, a brightness constraint at a pixel is a line. So with more points, we will get intersecting lines. Getting least square is finding that intersection!
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136997630-88ce76f2-a957-4b5f-ab10-588b5417be8b.JPEG" height="300" width="width"/>
        </p>

    3. Point with a good optic flow is usually a harris corner, because of **the same second moment matrix**, and for having it solvable, we don't want its **condition number to be too large, or both of them to be too small (noise)**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136997634-00c2870e-4a60-4253-bb9e-71f7ff85d057.JPEG" height="400" width="width"/>
        </p>

5. Problems to Lucas-Kanade: 
    1. Brightness Constancy doesn't hold: use sift maybe 
    2. Points don't move like its neighbors (specific to Lucas Kanade) - motion segmentation
    3. Motion is big! (not just one pixel)
        1. Taylor Expansion doesn't hold anymore, need bigger step. Use Lucas-Kanade iteratively. find the best ```(u,v)```
        2. This could also lead to local minima. Reducing the resolution will make the motion less than a pixel 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/137164996-4b8fda85-553e-4945-a2cd-4b946c298e73.png" height="400" width="width"/>
            </p>

            - So we have "hierarchical LK", which is based on Gaussian Pyramid. run iterative IK on small scale image, then move on to the larger one 
                <p align="center">
                <img src="https://user-images.githubusercontent.com/39393023/137165533-c26499bf-0cd8-4239-b947-fc5949572982.png" height="300" width="width"/>
                </p>
    4. Too many points to compute! Use sparse LK, so calculate (u,v) that're at certain locations. It's in ```cv2.calcOpticalFlowPyrLK()```
    5. One inherent contradiction: neighboring pixel's neighbors, though overlap, are assumed with different (u,v) for different pixels.

6. Image Pyramid: developed in 1983: also have "laplacian images"
    1. Separable Filters can move horizontally, then vertically. 5-tap filter: ```[1,4,6,4,1]/16``` on 5 pixels. Then move the filter 2 pixels to the right: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137169689-c4866883-1d19-44ce-9739-6aa1c088d837.png" height="200" width="width"/>
        </p>
   
   2. Reduce is easy. Expand: use a 3-tap filter ```[1/8, 3/4, 1/8]``` on coarse pixels to generate odd fine pixels. Then use 2-tap ```[1/2, 1/2]``` on coarse pixels to generate even fine pixels (because there's no correspondence, so it's just interpolation)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137170780-24d5cb14-2942-423f-9cfc-24e5d8cf6e98.png" height="400" width="width"/>
        </p>

    3. apple-orange blending: 1983 ACM transaction cover. 1. Get Laplacian Pyramid 2. half apple, half orange 3. add half orange, half apple. So they're blended much more in low frequency than high frequency (if you just put two halves together, the sharp edge will be a high frequency.) **So reduce-expand using Laplacian Pyramid is a bandpass operation!**

7. Similarity = translation + rotation; perspective = projection of one plane onto another 
    - Velocity in general similarity can be written as: sum of linear velocity + angular velocity. Note cross product can be expanded: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137356631-d22a3abc-e3fc-477e-bf1a-12002c56cf9b.JPEG" height="400" width="width"/>
        </p>

    - The scenario for computer vision, is the camera and your body have relative motion with a scene object. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137524237-b98abd2e-baed-4ab7-806c-e88a66896f1b.JPEG" height="200" width="width"/>
        </p>

    - The **goal is to evaluate image pixel displacement(velocity), u,v, or vx, vy**. Take derivative of X,Y (world frame)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137361129-a9055d36-3dad-4f14-badb-ab2ebd4563cd.JPEG" height="400" width="width"/>
        </p>

    - So expand the matrix form velocity along x, y axes
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137524239-eb6970ab-6479-4bed-9166-11b2c655ae85.JPEG" height="300" width="width"/>
        </p>

    - Then two tricks to have a clean version of this: rotation about z axis is not affected by z, or f. 2. rewrite ```X=x*z/f```. 

    - So we can find relative translation that has to do z, relative rotation don't. So when taking a panorama, don't walk around, rotate
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137524240-ddc5e98c-ee09-45bd-8aef-b01338807535.JPEG" height="600" width="width"/>
        </p>

    - Rearrange: 8 params, instead of 10. (d below is distance from the plane to the body frame origin. x,y are image coords)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137533179-3803d308-b9b9-4744-ad98-8df675f91c9c.png" height="100" width="width"/>
        </p>

    - If some pixels belong to the same plane, **then we can use the same motion model above!**. 
    - One more simplification is: if the distance on the plane is small? we can omit ```x^2, xy, y^2``` terms. This will leave us with 6 params, affine transform
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137534428-9aea23eb-1b95-4a2d-949b-0f56ccc86865.png" height="100" width="width"/>
        </p>

    - **Therefore we can apply brightness constancy** in a larger window. With the same params, instead of the same u,v. Looser condition
          <p align="center">
          <img src="https://user-images.githubusercontent.com/39393023/137535202-61196993-6a2c-4a28-8200-d33b3da04d8f.png" height="200" width="width"/>
          </p>

    - To solve for the params, we minimize the error using least squares
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137535428-08a7d34a-b1a0-4ae9-9540-aec884f43f16.png" height="400" width="width"/>
        </p>
