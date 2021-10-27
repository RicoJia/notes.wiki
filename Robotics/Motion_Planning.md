========================================================================
## Basic Flow (Acadmecism, old school)
========================================================================
1. Front End - Path Planning (High Dimension -> Rough Low Dimension Solution)
    - Discrete Space
    - Methods: 
        1. A*, Dijkstra
        2. Jump Point Search (Based on A*, most cases it's better, but there're exceptions sometimes.)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/138496934-ae55cc83-4e45-4b57-8592-46ce93f27266.jpeg" height="400" width="width"/>
            </p>
        3. Sampling Based Method
            - PRM
            - RRT (随机撒点，将这个点连到最近的树上，盼望收敛，但不是最优)
            - Optimal Sampling-based Methods (RRT*)
            - Informed RRT* 
        4. Kinodynamic Path Finding: consider kinematic constraints
            - state, state boundary value optimal control problem
            - State Lattice Approach (high dimension A*)
            - Kinodynamic RRT* (Common)
            - Hybrid A* (Common Method)

2. Back End - Trajectory Generation & Optimization
    - Continuous Space
    - Methods 
        1. Minimum SNAP Trajectory Generation
            - Differential Flatness?
            - Closed form solution to SNAP
            - Time Allocation
        2. Soft and Hard Constrained Trajectory Optimization. What constraints - dynamic constraints
            - Soft: having a tendency to generate this
            - Hard: enforcing it.
        3. Markov Decision Process based (MDP)
            - Uncertainties & cost,
            - Minimax Cost
            - Value iteration, Real time Dynamic Programming
        4. MPC (Model Predictive Control)
            - Linear MPC
            - Non-linear MPC

2. Other Navigation Methods: 
    - End-to-End Navigation: directly from sensor information to navigation. **Active research, but not applicable yet** 
    - Navigation based on Neuro Nets 

3. Now: realtime 3D point generation, estimate cost to get to a point
    1. Basic Requirements: 
        - collision free 
        - Kinematically executable 
        - Smooth 
    2. A good roboticist: 
        - If the problem doesn't exist, it's not a problem
        - Must be an engineer first, know how things are implemented
        - Hot topics are just hot, don't follow them blindly
        - Don't just do things on simulation, do it in real life
        - Prefer simple yet effective solutions
        - Be honest, face problems
        - Don't do it, or do it well
        - Before Criticizing, try it. 

========================================================================
## Search Methods 
========================================================================
### State Lattice Methods
1. From the current state, steer at different angles
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138504880-1e1479fb-e2be-4432-8e22-6d89a51444ea.jpeg" height="400" width="width"/>
    </p>

2. Disadvantages: 
    - Graph is too big, takes too long 

### Hybrid A* 
1. Basic Principle: 
    1. Maintains the grid. But in each grid: 
        - find the best state lattice in that grid
        - Use that state Lattice 

    2. Illustrations
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138506822-4c03bfd9-fb82-4bad-a39c-a7b7a1d503b9.png" height="400" width="width"/>
        </p>  

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138507424-2f79968e-e907-498e-867a-83f382b8aab7.png" height="400" width="width"/>
        </p>

========================================================================
## Sampling Based Methods
========================================================================
### PRM 
1. PRM (early): 随机撒点,剔除冗余点，盼望收敛
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138497517-1fbf0139-7558-4f9a-9142-ab0aa45cf0db.jpeg" height="200" width="width"/>
    </p>

### RRT*
1. Working Principle: 当加入新点时，1. Find min total cost vertex within a radius. 2. rewire the graph
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138501536-bc25a485-7108-471e-986a-e27fe772f203.jpeg" height="400" width="width"/>
    </p>

2. Disadvantages: Will converge to an optimal path
    - Vertex search and rewiring takes a lot of time!

3. Advantages: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138498200-addecf66-787d-4ce1-9445-63bb34e64368.png" height="400" width="width"/>
    <figcaption align="center">caption</figcaption>
    </p>

### Informed RRT
1. 在已有的路径上画一个椭圆，并不停缩小椭圆范围, 比RRT* yao好
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138502045-351ea10a-aa7b-44dc-a90d-8acadc41b231.png" height="400" width="width"/>
    </p>

### Kinodynamic RRT*
1. Follow RRT* path
2. Sample a random state? 
3. Solve two state boundary optimal control problem

## Trajectory Optimization
1. Minisnap - Vijay Kumar, getting waypoints, flight through hoops
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138509501-e5b7290e-1ea7-4777-8192-79e62a03ec9e.png" height="400" width="width"/>
    </p>

2. Working Principle? 
    - After generating a trajectory using the path waypoints, if a segment has a collision, then get the mid point of the two waypoints.

========================================================================
## Maps 
========================================================================
1. 2.5D map: https://github.com/anybotics/grid_map
    1. Fixed camera angle 
        <p align="center">
        <img src="https://zh.wikipedia.org/wiki/%E5%81%BD%E4%B8%89%E7%B6%AD#/media/File:Lincity-ng.png" height="400" width="width"/>
        </p>
    2. every 2D pixel has an elevation 
    3. 可以对网格进行密集的切分, grid map can be queried O(1)

2. 二叉树可以用来表示3D 物体位置: (octomap): 
    - one child has 8 neighbors 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138514137-df5fa06f-5355-4437-8a6c-03fbe5383dbc.png" height="300" width="width"/>
        </p>

    - So 1 3D position can lead to this "sparse" constellation
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138514500-e155d3a8-821d-4ec8-b0db-fe4055dea87c.png" height="400" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

    - Indexing time: You need nlog(n) time to search thru a tree

3. Voxel Hashing
    - Most sparse, used for RGBD reconstruction
    - principle
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138515500-2d001e02-64cd-410c-8394-e4092a361686.jpeg" height="400" width="width"/>
        </p>

4. Point Cloud: point cloud library
    - unordered, 
    - No index Query
    - Rotational camera might be cheaper

5. Distance Field maps: TSDF (Truncated Signed Distance Functions), ESDF (Euclidean Signed Distance Functions)
    - positive distance from camera to obstacle. From obstacle to inf is negative distance. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138566324-ec7abb95-bdf4-4eec-bcea-a75940f14234.png" height="400" width="width"/>
        </p>

    - But it only cares about distance within a certain area. Outside the area is NA. So not very useful 

    - ESDF instead has all the values. Fiesta ![Link](https://github.com/HKUST-Aerial-Robotics/FIESTA)

    - Voronoi Digram Map: at the center of the polygon stands a cell tower. Points within a polygon has the center as the closest cell tower
        - Skeleton Map? Extracts "skeleton" out of ESDF and does planning on a voronoi diagram map?
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/138566938-80fc8acd-e74f-4a94-974f-c3acaa53d34c.png" height="400" width="width"/>
            </p>
