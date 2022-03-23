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

========================================================================
## ICP 
========================================================================
### SVD Method

