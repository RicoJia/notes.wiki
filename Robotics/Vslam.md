========================================================================
## Basics 
========================================================================
1. Sparse vs Dense SLAM: simultaneously build a map, and in parallel try to localize
    - Mi's floor cleaning robot uses 2D Lida, Dyson's uses 3D camera 
    - DJI: Stereo 
    - Waymo: High Precision 3D Lidar
    - Tesla, Mobile Eye: cheap cameras
    - Sparse is just some points, Dense: you can almost see the environment
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/151580543-f523c4d2-2088-48f8-8cee-f85fa312bf0c.png""" height="400" width="width"/>
        </p>

2. Basic Principle: 3D to 2D projection from. Challenges:
    1. Loop Closure (can I recognize the loop?)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/151584486-c088b050-1518-46ec-8717-6bb0015d5de0.png""" height="100" width="width"/>
        </p>

    2. Fast moving, strong rotation. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/151584488-1422c79e-e73c-4588-aa30-2491029d250f.png""" height="300" width="width"/>
        </p>

3. ENFT-SFM: loop closure
    - match common features among different subsequences? Important for loop closure 
    - eliminate global drift, by optimizing on all the frames
    - Framework: Non-consecutive feature tracking. 
        1. Input frames
        2. Consecutive feature tracking (ORB, SIFT)
            - "first pass":  match SIFT features by dividing differences of the first and second candidate
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/151584477-f81afe13-376d-488d-ab7c-84c0b054b6de.png""" height="100" width="width"/>
            </p>

            - Feature matching failures: 1. no guarantee a feature can be extracted out 2. Might be other repetitive features

        3. Non consecutive track matching (second pass?)
            - Estimate homography between two frames iteratively. Use inlier matches in first-pass matching (RANSAC). You can search along epipolar lines.  
            - How to match partially overlapping non-consecutive frames? (loop closure!)
                1. Fast matrix (coarse estimate)
                    1. Each frame has a group of feature Descriptors. Get their average as "track descriptor"
                    2. Hierarchical K means to cluster track descriptors, and get the distance between frame
                    <p align="center">
                    <img src="https://user-images.githubusercontent.com/39393023/151590293-30035bf7-72ff-4382-b1b3-c768e8e9125c.png""" height="400" width="width"/>
                    </p>
                2. Start from the best estimates in the fast matrix, then refine the matching matrix. 
                <p align="center">
                <img src="https://user-images.githubusercontent.com/39393023/151590290-7218e732-bf0b-4abe-841c-4da93ceb7dea.png""" height="400" width="width"/>
                </p>
        4. SfM 
        5. Localize
        6. Flowchart
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/151584482-393dbe45-c4ee-48cf-8037-ca1f6f26a2df.png""" height="400" width="width"/>
            <figcaption align="center">caption</figcaption>
            </p>

4. Sensors
    1. RGBD Cam: structure light (intel realsense, Microsoft-Kinect v1). So it's still stereo vision, but instead of passively receiving light, you project light using a projector. Then, you receive the light, get its image coord, do the subtraction, then you get the depth of the object. Of course, they usually generate light stripes so they can be easily identified
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137447842-f9524c95-1efb-4d20-979f-7ef5011331db.png" height="400" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137447835-f8a32f71-6bde-451a-8eb7-9099adcbe687.png" height="400" width="width"/>
        </p>

    2. Lidars
        - solid vs mechanical lidars: solid has small view angles, mechanical is 360. Most is mechanical. 
        - multi-beam lidars, velodyne, 16 beams at the same time

5. Resources 
    1. [知乎总概论](https://zhuanlan.zhihu.com/p/113616755)

========================================================================
## Gmapping 
========================================================================
1. check cpp params https://www.guyuehome.com/14967
    - save map: ```rosrun map_server map_saver -f map``` 

### Theory
[summary](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa12/slides/gMapping.pdf)
1. The problem is to evaluate the joint probability ```p(xt, mt | zt, ut)```, which can be decomposed into two problems: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648625-5a4975a9-4eea-43f0-acc2-2bda20c9aca7.JPEG" height="200" width="width"/>
    </p>

    - So this is **rao-blackwellized particle filter**, which marginalizes on ```x_t``` first, and the **rao-blackwellized theorem** says the performance will not degrade. 
2. ```P(xt | zt, u1:t) -> eta * p(zt|xt) * transition p(xt | xt-1, ut-1) * prior p(xt-1 | ut-1, zt-1)```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648628-d2f0f773-4821-4a5b-99a1-12d55c57dead.JPEG" height="500" width="width"/>
    </p>

3. However, in traditional particle filter: we may not have enough particles to estimate the real distribution (aka target distribution), so we might yield to 
    1. particle impoverishment[notes](https://github.com/RicoJia/notes/wiki/Tracking)
        - target distribution is the real distribution, proposal diestribution is our estimate.
    2. Particles might lose diversity. 
    3. Fast slam was the first method for LIDAR mapping. But it was using the above method. And remember, **each particle has a map and the pose**

4. So, gmapping is using scan-matching as a way to estimate the most likely ```p(xt | xt-1, ut-1) * p(xt-1 | ut-1, zt-1) ~ P(xt | zt, u1:t)```, given the optimal map from the previous method. For each state, the scan-matcher will find the most likely pose ```X_in``` and the likelihood of this pose. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648631-d7d82b3b-c582-4096-801c-3556a242b68c.JPEG" height="400" width="width"/>
    </p>

5. Then our **proposal distribution** is assumed to be gaussian. Sample k samples around ```X_in```. Then, get eta, then calculate ```miu```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648632-a40982ff-85c4-481b-a0f1-54baa474fd94.JPEG" height="400" width="width"/>
    </p>

6. At the end of this state, we update the weight, and update the map associated with it. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648633-8569bc5e-c1a9-41a5-a8a6-0247d49122b5.JPEG" height="400" width="width"/>
    </p>

7. At the end of the whole iteration,after all states, we resample
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/163648635-0ccb91cd-fa0a-45f9-93f2-3d0351b2c9d9.JPEG" height="400" width="width"/>
    </p>

8. Whole algorithm
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/163738500-9ef99066-a2f4-4f1c-8200-78c30595535c.png" height="700" width="width"/>
    </p>

========================================================================
## Scan Matching  
========================================================================
1. Summary
    1. Mainstream: Lidar. Camera is influenced by lighting
    2. Direct matching. Main stream SLAM do not use ICP, since it needs a lot of iteration and sensitive to initial value

2. gmapping Resources
    - Principles
        1. [胡居讲解](https://www.guyuehome.com/14967)
        2. "[UC Berkley Slides](http://people.eecs.berkeley.edu/~pabbeel/cs287-fa11/slides/gmapping.pdf)
        3. [Another complement](https://blog.csdn.net/liuyanpeng12333/article/details/81946841)
        4. [weight calculation](https://zhuanlan.zhihu.com/p/57566566) 
        5. Scan Matching intro: http://andrewjkramer.net/lidar-odometry-with-icp/
    - Implementation: 
        1. https://blog.csdn.net/qq_36059536/article/details/90410782
        2. https://blog.csdn.net/m0_63647490/article/details/123130882
        3. https://cxx0822.github.io/2020/05/05/gmapping-suan-fa-yuan-li-ji-yuan-dai-ma-jie-xi/
        4. [grid slam source code](https://github.com/ros-perception/openslam_gmapping/blob/melodic-devel/gridfastslam/gridslamprocessor.cpp)
    - ICP 
        1. Find Point cloud data. Kramer Dataset: 
            https://github.com/1988kramer/intel_dataset/tree/master/data 

========================================================================
## ICP & NDT - The Scan Matching Step 
========================================================================
1. Summary 
    1. SVD
        - eigen to tf transform
    2. Gauss-Newton
        - [flow chart](https://blog.csdn.net/weixin_41281151/article/details/109439049)
        - [SVD](https://github.com/ydsf16/lidar_slam/blob/master/src/icp.cpp)
        - [Gauss-Newton](https://github.com/suyunzzz/Iterative-Closest-Point-ICP-/blob/main/src/icp_GN.cpp)
    3. Installation. [article](https://chowdera.com/2021/06/20210602213411499x.html)
        - fmt: You need to link the library as well

#### SVD Method
1. Minimize sse, first realize we can decompose this promlem into 2: get R, then  get t. **Errata: should be miu_x-Rmiu_y - t**!!
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/159785120-11526a16-8f78-4415-b335-98cd20d3ada7.jpg""" height="700" width="width"/>
    </p>

2. For getting R, we can simplify the problem to 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/159785125-9704ef5e-2dba-4718-9a8c-9f6462bfa712.jpg" height="400" width="width"/>
    <figcaption align="center">Now we have only 1 term!</figcaption>
    </p>

3. Two get the argmax of the above term, we can consider that term to ```Tr(AA^T)``` form. Then we're golden. However, we also need: ```Tr(AB) = Tr(BA)```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/159785127-189fc2cd-3604-4ebf-8ecf-a15574aeb54e.jpg""" height="800" width="width"/>
    </p>

4. Yes, with ```H = Y' X' ^ T```, we can find ```R = V U^T``` (```H = U E V^T```) such that ```Tr(H) = Tr(AA^T)```. Note ```X' = [ (x1- ux) | (x2 - ux) | ... ]```. ```t = ux - R*uy```. **Errata: should be t = miu_x - R*miu_y**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/159807710-63addff3-753d-4976-9a41-885584ffc368.jpg""" height="700" width="width"/>
    <figcaption align="center">caption</figcaption>
    </p>

5. Advantages, Disadvantages
    - ```svd``` does something, but it is not good enough for scan matching.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/160262331-5832a94a-384c-4ce2-9b80-6593874f7d97.png""" height="400" width="width"/>
        <figcaption align="center">Before ICP-SVD Matching</figcaption>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/160262330-09feb880-8d6d-4b1e-b657-08aa408a828c.png""" height="400" width="width"/>
        <figcaption align="center">After ICP-SVD Matching</figcaption>
        </p>
    - advantages:
        1. simple calculation.
    - Disadvantages:
        1. initial positions matter, because we are just trying to minimize over all points. So if two point clouds are too far off, we may not be able to align them.
        2. Point matching is expensive, and we may have multiple points matched to the same points (which is wrong)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/161448172-5e0d8682-14e4-4977-af95-5d4cfbdb1497.jpg""" height="300" width="width"/>
            </p>


#### Gauss Newton Method
1. We're trying to minimize the function: ```1/2 sum[(xi - T*yi)^2]```. (sum of squared error, e), in terms of params ```epsilon = [tx, ty, tz, theta_x, theta_y, theta_z]```
2. For a single pair ```xi - (R*yi - t)```, Take derivative wrt epsilon, we can get J, in the following form, using the R's derivative from right disturbance 
3. But we are trying to get sum of squared errors. So, we need to sum up ```(Ji^TJi)```, and ```J^T*e```. 
4. Update ```t```, ```R``` using the right disturbance
5. Full thing
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/160329745-76fdedaf-2667-4da7-9572-26ee0bfa1eb8.jpg""" height="700" width="width"/>
    </p>

### NDT - Normal Distribution Transform
1. Assumption: if we divide map into cells, then point clouds (reference, current) both **has normal distribution** in each cell. So the objective is to find such a transform ```T```, that makes the ```yi' = Tyi``` have a similar distribution as the reference pt cloud 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/161465069-5fdb9804-883a-4581-b0f3-385196cf8852.jpg""" height="700" width="width"/>
    </p>

2. Reference [Principle](https://www.cnblogs.com/21207-iHome/p/8039741.html)
