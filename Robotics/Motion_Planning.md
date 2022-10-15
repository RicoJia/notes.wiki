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

3. Other Navigation Methods: 
    - End-to-End Navigation: directly from sensor information to navigation. **Active research, but not applicable yet** 
    - Navigation based on Neuro Nets 

4. Now: realtime 3D point generation, estimate cost to get to a point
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
## Search Based Methods 
========================================================================
### Basic Concepts
1. C space is space that **contains all robot configurations**. You have to access the list and modify
    - a robot is a point in C-space.
    - need to represent the obstacles in C-space too. They can be simplified as balls (conservative, with inflation).
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139700617-13564817-e94b-4d68-99fe-8ada14efcea9.png" height="200" width="width"/>
        </p>

2. Graph Search
    1. Setup: a map is a bunch of node, with connectivity. (undirected, cyclic, weighted)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139703025-ac39b616-13b6-42b1-af19-186990d7d1ba.JPEG" height="200" width="width"/>
        </p>
    2. So finding a path, is to search on a huge graph, yielding a search tree. The tree might be too big, so need to use heuristics to cut off the graph
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139703029-1fb62881-c30f-49bc-8f9c-5871cb1c1bbb.JPEG" height="200" width="width"/>
        </p>
    3. Then backtrack from the node
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139703032-642c3225-0395-47ea-898d-843a1dc4cb71.JPEG" height="400" width="width"/>
        </p>

3. Completeness: can find a path if there exists at least one. 

### BFS, DFS
1. BFS, DFS: use queue/stack and add nodes into it one by one, and pop nodes FIFO, LIFO
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/139722087-9b2a2707-130b-45ea-86bc-90cf16e95c09.jpeg" height="600" width="width"/>
    </p>
    - BFS is better, because DFS does more redundant search??
    - When the cost for all edges is 1, BFS will find the best path.

2. But what if the cost of edges is not all 1? Use heuristics (cost to goal), in Best First Search algos: Greedy Best-First-Search, Dijkstra, A\*
    - Cost has to do with energy and terrain
    - Open List, Closed List(nodes that have been examined)
    - **Open list can use**: ```std::multimap```, ```std::priority_queue```, ```std::make_heap```

### Best Search Methods
1. Greedy Best Search
    - Not optimal, coz it doesn't consider the cost to get to the current node.
    - But can be complete with a closed list, so it doesn't get stuck in a loop
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139739145-94ef5db6-5703-4033-8602-9f93e50ab60d.JPEG" height="400" width="width"/>
        </p>
    - Procedure
        1. Open List with start node, closed list.
        2. Loop until loop is empty 
            1. Pop the first node in the priority queue,
                - mark it as visited
                - and put it in closed list
            3. If the node is goal, quit
            4. For each neighbor node, If "unvisited": 
                - mark as to_visit
                - calculate ```h(x)```, update it h(x) with ```min(h(x), h(x)_0)``` 
                - push on to priority queue
        3. Back track from goal node in closed_list

2. Djikstra: all nodes will be explored. Like BFS. 
    - use cost to the current node ```h(x)``` only. Can't see how far we are to the goal
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139739147-08a8462b-cb5e-4cf6-93cf-54934a8ca55d.JPEG" height="400" width="width"/>
        </p>

    - Procedure: similar to greedy, except ```h(x) -> g(x)``` (existing cost)

3. A*: same as Greedy, except ```h(x) -> h(x) + g(x)```
    - As long as **heuristics < actual cost** (admissible), we have optimal
        - L2 norm, L3 norm... 0 distance (Dijkstra) are all admissible, but they're not close to the true cost
    - **In practice, this is what we need to spend time on.**
    - A start is more goal oriented
    - weighted A*, epsilon * h(x). Can be orders of magnitude faster than A*.

4. Heuristics:
    - There's a closed form "best heuristics": cost when no obstacle (aka diagonal)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139899672-d6dd829e-db7d-424d-a2d9-328a5b7cbd86.JPEG" height="400" width="width"/>
        </p>

    - Tie breaker: prefer straight line over big turns: (similar triangle when straight)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/139899683-077c8ae9-8093-40af-a3ae-bb421ed57044.JPEG" height="400" width="width"/>
        </p>

    - [Heuristics Comparison](https://www.growingwiththeweb.com/2012/06/a-pathfinding-algorithm.html)

### Jump Point Search (JPS)
1. Jump Point Search: truly outperforms the tie breaker, by not expanding neighbors that lead to the same cost ```g(x)```. Biggest Difference from A* is the neighbor list. "Jump neighbors"
    1. Phylosophy:
        1. Why choose a point as neighbor, if there's a cheaper/ equally expensive way to get to it?
        2. We just forcus on the horizontal, vertical, and diagonal directions, because other rows, columns, diagonal cells will be visited next time
        3. Prefer straight lines. Horizontal, Diagonal, Vertical.
        4. We may visit more points, but pushing, popping for queue are ```O(log n)```
    2. Reality: Many times slower than A*, if the map is big

2. Define the forced neighbors: **neighbors that we HAVE TO visit the current node first**, because it's blocked by an obstacle so no other way can be cheaper. Therefore, the node with at least one forced neighbor must be evaluated in the future. 
    1. Two types of nodes with forced neighbors: 
        - For completion, goal is qualified as a Node with at least one forced neighbor
        - by pattern matching
    2. add the node with a forced neighbor to OL.
        - if we hit an obstacle/wall right on, it's not considered a node with forced neighbors
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/140546582-943f4532-26db-4e1a-8c6d-33dbbe4f4656.JPEG" height="400" width="width"/>
        </p>

    3. Now you must be wondering: are we missing something if we don't add the obstacle/wall? Nope. think: when there's no obstacle, goal node will be added in one scan as a "node with a forced neighbor". Then it gets evaluated, popped, and the path will be a simple straight line!

3. Our goal is to find a node with forced neighbor, in 8 directions, as a new **jump point neighbor**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/140546565-2cd8cc40-e6a5-4b19-a916-62b1dea36d5a.JPEG" height="400" width="width"/>
    </p>

4. for a quadrant, 1 out of 4: 
    1. from the current "look-ahead" base point, look diagonally**by one rectangle**. If this cell has a forced neighbor, add it to open list  
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/140546575-4ff88354-71eb-47eb-ac64-a4e581127d9b.JPEG" height="400" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>

    2. from the current "look ahead" base point, look straight. We just look straight, and not the row above/below us, because they're cheaper to get to (later, when we move 1 cell diagonally)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/140546576-3255eb3e-f7a9-457b-9b0f-dae66cbbfd1b.JPEG" height="300" width="width"/>
        </p>

    3. Before this step, if the current look-ahead base point has a forced neighbor, add to OL. Else, If still nothing is found, move diagonally
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/140546578-fd114612-fdeb-49f4-b776-b5294aaa42aa.JPEG" height="300" width="width"/>
        </p>

5. The **BEST tutorial** I found is actually [this, with pseudocode](https://gamedevelopment.tutsplus.com/tutorials/how-to-speed-up-a-pathfinding-with-the-jump-point-search-algorithm--gamedev-5818)
    - [JPS Online Demo](http://qiao.github.io/PathFinding.js/visual/)

### State Lattice Methods
1. From the current state, steer at different angles
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138504880-1e1479fb-e2be-4432-8e22-6d89a51444ea.jpeg" height="400" width="width"/>
    </p>

2. Disadvantages: 
    - Graph is too big, takes too long 

### Hybrid A* (TODO)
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

### RRT
1. [OMPL](1. OMPL example: example https://ompl.kavrakilab.org/OptimalPlanning_8cpp_source.html)
    1. Sample a new point: not occupied, goal biased (select goal with a certain probability)
    2. Find nearest in KD tree
    3. ```X_new``` is the point in ```X_sample```'s direction, but ```x_dist``` apart?
    4. Add ```X_new``` to the KD tree: if ```x_new - X_nearest``` is collision free
        -    Should save ```parent``` to node
    5. If ```X_new``` is close to the goal, back track

2. Disadvantages: In cluttered space, might take a long time to sample there. 
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/141825997-e96a4966-9a73-4c4d-85fb-17c482d15f9e.JPEG" height="800" width="width"/>
</p>

3. nice example: https://github.com/AtsushiSakai/PythonRobotics#optimal-trajectory-in-a-frenet-frame
4. Frenet-seret frame planning? 
5. Ego Graph 
    <p align="center">
    <img src="https://www.researchgate.net/profile/Kristof-Van-Laerhoven/publication/273788606/figure/fig3/AS:667693535490048@1536201952056/Ego-graphs-depicting-the-ego-node-in-the-middle.ppm" height="200" width="width"/>
    </p>

### RRT*
1. Working Principle: 当加入新点时，1. Find min total cost vertex within a radius. 2. rewire the graph
    - Consider the nearest x neighbors's total cost to goal: f(a_new) < f(b_new) < f_c(new), then a connects to new
    - Rewire: C_new is better? 
    - After you find the solution, keep iterating. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141826000-01e0b9be-3ed1-4d1f-b757-ece541bae7e2.JPEG" height="300" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/138501536-bc25a485-7108-471e-986a-e27fe772f203.jpeg" height="300" width="width"/>
        </p>

2. Disadvantages: Will converge to an optimal path
    - Vertex search and rewiring takes a lot of time!

3. Advantages: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138498200-addecf66-787d-4ce1-9445-63bb34e64368.png" height="300" width="width"/>
    </p>

### Informed RRT
1. 在已有的路径上画一个椭圆，并不停缩小椭圆范围, 比RRT* yao好
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138502045-351ea10a-aa7b-44dc-a90d-8acadc41b231.png" height="400" width="width"/>
    </p>

### RRT Connect: 
    - grows tree from goal and start. 
    - Question: 
        1. how the two ends connect each other? 
        2. If in cluttered space, how do they meet? 

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141825998-8ffd1db5-b1e9-4f16-9313-77de546d1987.JPEG" height="600" width="width"/>
        </p>

## Trajectory Optimization
1. Minisnap - Vijay Kumar, getting waypoints, flight through hoops
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/138509501-e5b7290e-1ea7-4777-8192-79e62a03ec9e.png" height="400" width="width"/>
    </p>

2. Working Principle? 
    - After generating a trajectory using the path waypoints, if a segment has a collision, then get the mid point of the two waypoints.

========================================================================
## Kinodynamic Planning 
========================================================================
1. Kinomatics: position, collision with obstacles. Dynamics: force, acceleration, velocity. Why KinoDynamic? 
    - Old school is coarse path planning to fine trajectory optimization. But if we can be a bit more fine in path planning, trajectory optimization will be easier
    - Consider this scenario: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141833070-6225e354-e748-4bfd-a3bb-d3232e0cb96a.JPEG" height="400" width="width"/>
        </p>

2. Car Models
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/141833068-14b2de07-03f2-446b-a3e8-4d5d80ba873c.JPEG" height="400" width="width"/>
    </p>

3. Kinodynamic RRT\*:
    - Path added as a curve.
    - In RRT, a straight line might hit a collision. But in Kinodynamic RRT\*, that line may not.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141826002-ab057d4b-077a-4ee5-9f8a-1608533f0f58.JPEG" height="400" width="width"/>
        </p>

### State Lattice Planning
1. A lattice graph is not just grid + theta - each node is (x,y), but an edge is an **Action**. Two ways to do it: sample in control space, sample in state space. 

2. Sampling in control Space. Easy to implement, but you need to forward simulate each state.
    1. For every state in search tree, sample a control ```u```
    2. Integrate motion, see if there're collisions
    3. Add the motion as an edge to the graph
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141834794-1c7fa176-db66-45a2-97a2-e518b4cd149f.png" height="400" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141831999-4d3301cb-4bd0-446d-903f-9e99bdf8193e.png" height="300" width="width"/>
        </p>


    4. E.g., Drones will get input as acceleration or jerk (derivative of acceleration). The whole model is an "integrator". Since A is a nilpotent, it eventually will become zero. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141833066-fa4cddb7-4aea-44e1-ac20-da35b42bc8b5.JPEG" height="800" width="width"/>
        </p>
    5. Disadvantages: 
        1. **Not goal oriented, you just randomly take actions**
    
3. Sampling in State space: Higher efficiency, needs to solve "boundary value problem"(BVP)
    1. Given start state and interval T, for every neighbor, 
    2. solve for the control.
    3. Repeat the same for the outer neighbors. 
    4. Question: why two layers if the next waypoint is not known yet? Also  
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141835548-c0ef916b-8e9e-4e6f-a219-8ee6ce7bf3f6.png" height="400" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/141833063-57c6055f-08ee-4a06-8e29-fdf86e532e44.JPEG" height="400" width="width"/>
        </p>

========================================================================
## Trajectory Optimization
========================================================================
1. Why do we still need to optimize the path? Cuz Hybrid A\* might not give you the best path
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/142747170-6d9c5235-4117-40f6-8da6-49fd1e47b7c6.png" height="400" width="width"/>
    </p>

    - We need: smooth path, i.e., the speed needs to be consecutive.

2. Differential Flatness - System ```x_dot = f(x,u)```, where the algebraic combination of some x, u and their derivatives can represent the whole system. Then the subset of (x,u) is called flat outputs

3. Quadrotor Example of differential flatness
    1. 12 States, including xyz, RPY, and speed in their body frame. Then newton formula describes the net force, and euler eqn for net torque. Note the rotor forces must be perpendicular to the plane
        - Notations: ```[w_x, w_y, w_z]``` represents the axis of rotation in **BODY frame**. ```zw = [0, 0, 1]```, ```zB = z column for R_WB```, the body frame ```[xB, yB, zB]``` in world frame
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/142904894-107ea2e5-b589-4ef6-8c90-160b1c859ee2.JPEG" height="700" width="width"/>
            </p>

        - From Newton's eqn, we can get ```[xB, yB, zB]```
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/143315772-febee033-4d5e-42e8-9c6b-bed411c44639.JPEG" height="200" width="width"/>
            </p>

            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/143315773-e4f0bbfb-3530-47a7-9c6e-f2bb71f1a1af.JPEG" height="600" width="width"/>
            </p>

    2. Getting ```w x Zb```: **we can see they can be represented using (x,y,z) and their derivatives, too**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143320240-a9582612-5ce4-4c4b-92a6-2e104c74a02a.JPEG" height="400" width="width"/>
        </p>

        - Here, u1 is the input force that we know. ```a_dot``` is ```x'''```, **zb = Z axis of the Body frame in world frame** So ```w x Zb``` can be represented by (x,y,z,theta) and its derivatives of different orders
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/143320242-dea3b24e-214a-4d5f-8f27-66bd1081a711.JPEG" height="400" width="width"/>
            </p>

        - Represent ```wx, wy``` in body frame using (x,y,z, theta)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/143375655-eb741fba-1aaa-4532-b2b6-b555e2cc18c4.JPEG" height="300" width="width"/>
            </p>

        - Represent ```wz``` in body frame using (x,y,z, theta)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/143375656-c98df3cd-f3e4-4d08-b541-7ddb4c3c3ec5.JPEG" height="400" width="width"/>
            </p>

4. Differentail Flatness: the drone is an underactuated system, so we can represent the system using 4 params.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/142904897-5f8825ae-c474-4a5f-a860-f2329607c93f.JPEG" height="300" width="width"/>
    </p>

5. Main Controller lauyout: Note we plan in the space ```(x,y,z)```, its first and second derivatives, and yaw (theta above, psi here). **Our job in trajectory optimization is to figure out the 4 sets of values**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143383677-1acf12b0-de89-430d-8e5d-9012a10c789e.png" height="300" width="width"/>
    </p>


### Minisnap
1. For a 2D example, if we are given ```p,v,a``` as the start and end conditions, we need 5th order trajectory between each setgment. If given ```p,v,a,j```, we need 7th order. **Also note we can have a non-zero velocity here**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143385298-a8c39e3a-94cd-4f2e-8ebb-f0cb3293c108.jpeg" height="400" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144101140-6af661c1-5800-4c0e-a769-34350966169e.JPEG" height="400" width="width"/>
    <figcaption align="center">But we may want to have higher order to ensure "smoothness"</figcaption>
    </p>

2. Mini snap: from above, we know angular acceleration can be represented by snap and above. So the cost function ```J```, see below, is the integral of (snap)<sup>2</sup>. **This is why it'called minimum snap**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144101138-36b959de-6802-4480-9487-7fb8ba620031.JPEG" height="400" width="width"/>
    </p>

3. Smoothness: N = 5 for 1 segment, that we can minimize jerk. A mistake below: the constraints should be x, x', x''. Then we can write out x''' as p, and t, then minimize it.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144101144-b5887c58-e103-44d9-a6e7-88641a1a8071.JPEG" height="400" width="width"/>
    <figcaption align="center">caption</figcaption>
    </p>

4. **Important note:** for numerical stability, we should solve for each segment from T0
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144103965-653861f4-b04a-42ff-9a2e-31dcdad00774.JPEG" height="400" width="width"/>
    </p>

5. We define cost ```J``` as L2 norm of the 4th derivative of the sum of trajectory value at time t. Eventually, we want to minimize this.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144103967-a52baae9-a4af-4d13-97ae-23a56f68bb4c.JPEG" height="400" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144105673-d4f12a9a-47ba-4758-ab94-f86be75b4cf5.JPEG" height="300" width="width"/>
    </p>

6. The constraints -TODO has two: derivative and continuity, and derivative can represent continuity implicitly
    1. Derivative: when velocity, accelerations are given, we can write the following matrix for one trajectory (say [0, T])
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144299580-7ebdbed4-c326-44f2-bdc2-0cae2c287567.JPEG" height="400" width="width"/>
        </p>

    2. Continuity: when velocity and acclerations are not given, we take the above, and apply this constraint:
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144299585-190c4fc4-831d-476c-b7d5-be55bbe104c9.JPEG" height="200" width="width"/>
        </p>

7. GOAL: This is a convex optimization problem: 
    - J definition: for **ALL trajectories:**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478685-ae9eb6fa-867d-486e-ac8e-bcc2fac52a46.JPEG" height="300" width="width"/>
        </p>

    - And now we are trying to optimize J, which is all params P, eventually.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478688-bdb89c18-4787-4a13-8908-b5ab1c487cdc.JPEG" height="100" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144299587-c5602fec-36a4-4eb2-b803-4d1fe6a499a6.JPEG" height="300" width="width"/>
        </p>

8. A few challenges: 
    1. Challenge 1: Numerical instability. Solution: convert P to ```x_dots```, such as velocity and acceleration
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478691-1f2a940d-587a-47ba-b439-d5980b3103d8.JPEG" height="600" width="width"/>
        </p>

    2. We use a matrix to convert params to ```x_dots```, using the conversion matrix C, which also allows us to enforce constraints (p, v, a at start and end, and p at each waypoint)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478697-e988644a-5eca-4479-9a71-efa181471ca4.JPEG" height="300" width="width"/>
        </p>

        - Note C is, and we can enforce the continuity constraints here.
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/144478710-8669bd47-71b8-43d5-bf13-fb5ffc1255f8.JPEG" height="400" width="width"/>
            </p>

    3. Then J can be written in this form: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478702-3aae1987-ab5a-49e4-a8b9-fab4764b4113.JPEG" height="100" width="width"/>
        </p>

    4. Challenge 2: There are fixed variables we don't care about. So we separate the fixed variables and the variables for optimization.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478706-eea591d8-ecb3-484b-8718-abd7ddd228dc.JPEG" height="200" width="width"/>
        </p>

    5. So we can separate J into a fixed part (Xf) and a free part (Xp). Then, we get the derivative of this quadratic form, and get:
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/144478707-e570081d-b3f3-4dba-bb64-da80ea133577.JPEG" height="400" width="width"/>
        </p>

    
9. This optimization is applied to all waypoints, so it minimizes the whole cost. 

10. If the trajectory hits an obstable, add another waypoint in the middle and replan.Reasoning is: if we have inserted so many points, eventually the path will be close to the path. But there's no guarantee on efficiency, etc. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144481048-eae835fe-5908-4cac-93f7-f8464c129e4c.png" height="400" width="width"/>
    </p>


11. Convex Solution: 
    1. OOQP: good QP problem solver! Better than MOSEK. CVX is a matlap wrapper

### Minisnap Example: hw_5, using qp solver 
1. Minisnap Setup - because we're trying to optimize ```J=integral(x''''^2)```, ```x''''``` is snap!
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/145266218-a4222944-2564-40c4-8095-7530964996a9.JPEG" height="400" width="width"/>
    </p>

2. Q is still defined as above. Here is its implementation: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/145266223-a52d075b-5af1-4c64-aa43-e918fad7760e.JPEG" height="400" width="width"/>
    </p>

3. Constraints
    1. The polynomials and their derivatives
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/145266220-a891c983-efe3-488c-8137-c89dfb0bcc71.JPEG" height="400" width="width"/>
        </p>

    2. "positional" Constraints (derivative constraints)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/145266226-7f346bca-af72-4d95-b7d9-e19411adfc9f.JPEG" height="400" width="width"/>
        </p>

    3. Continuity Constraints (necessary if derivative constraints don't specify start and end points of two neighboring segments are the same!)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/145266228-49c0bd80-c3cc-4c0a-b74c-fa08e268eb18.JPEG" height="400" width="width"/>
        </p>
  
    4. So to sum up, ```A_eq``` is finally: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/145267184-5e20852a-73c8-4cde-9101-96667e40a7e7.jpeg" height="400" width="width"/>
        </p>

### Hard-Constraint Minisnap
1. get Q: The biggest thing is M matrix: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/145655825-a2495c69-25e3-4ae8-91b3-defe18f1f797.png" height="400" width="width"/>
    </p>

========================================================================
## MDP based Planning
========================================================================
1. MDP Probability Model Formalization
    1. Hay incertidumbre en los sensores y la ejecucion.
        - Incluyendo adonde va para explorar un espacio desconocido. Usa deep-reinforcement learning
    2. Depende del conocimiento del robot en esta incertidumbre, hay **dos tipos de MDP**:
        1. Probablistic, hay un modelo del ruido
        2. Non-deterministic, no hay ningun modelo del ruido

    3. Se define con: X(estado), ```theta``` (uncertainty, la incertidumbre), ```U```(accion), ```L(el costo)```. Y nuestro objetivo es minimizar el costo total.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146220834-362333cb-f232-4a2c-bea5-61847f069c6b.JPEG" height="400" width="width"/>
        </p>

    4. La transicion de los estatodos es la suma de estados sobre todos los ruidos posibles.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146220838-8ea9e348-7f71-4cf1-a106-7138d60647b6.JPEG" height="300" width="width"/>
        </p>

        - En realidad, p(X_k+1 | x_k, theta_k, u_k) esta establecida (set) a 1.

    5. Normalmente calculamos "cost to goal", que se puede considerar como el opuesto de rewards
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146220841-6c817918-c129-40ca-b445-3685703840c3.JPEG" height="300" width="width"/>
        </p>

    6. E.g.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146220844-5b273c1f-fb96-4153-bd78-2c8e90391a07.JPEG" height="400" width="width"/>
        </p>

2. Non-deterministic: want to minimize max cost-to-goal (minimax)
    - Djikstra:
        1. Initialize costs ```G``` to inf, and ```G(goal)``` to 0
        2. Push **goal** to open list
        3. while not finding **start**:
            - pop first item from OL
            - Evaluate each neighbor:
                - ```G_temp(k) = L(x_k, theta_k, u_k) + G(K+1)```. ```max``` here refers to the "worst case noise"
                - ```G(k) = min(G, G_temp)```
        4. Illustration
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146224437-4aa454d7-37dc-4456-9ed5-7e4f7097edaa.JPEG" height="400" width="width"/>
            </p>

    - Will ever stuck in a loop? No, because costs only adds. Once we find ```G_temp > G```, we will stop adding the neighbor and quit the loop
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146224442-84503b4b-7ac1-4454-a509-bac7bab0ef70.JPEG" height="500" width="width"/>
        </p>

    - A\* - just add admissible heuristic **to start**
    - Disadvantages:
        1. only applies to graph, not on continuous space
        2. Overly pessimistic

3. Probablistic
    1. Ya que tenemos un modelo de incertidumbre, podemos estimar expectation del cost-to-goal. (Bellman Optimal Equation)
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146224445-90930ae9-b332-413a-93fe-861fe543b0dc.JPEG" height="300" width="width"/>
        </p>

    2. Si supieramos (if we knew) el true cost-to-goal, podriamos elegir (would) la ruta facilmente. Pero no lo sabemos ahorita
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146230301-7b3ab05f-c72e-4fed-b2c3-64ec535a940c.JPEG" height="400" width="width"/>
        </p>

    3. Un metodo de estimar el true cost-to-gal es "value iteration":
        1. Inicializar cada cost-to-goal -> 0
        2. Definir un orden de evaluacion de los estados al azar (random)
        3. Si no converge
            1. por **todos los estados**:
                - ```G_temp(k) = min(uk) {E[L(x_k, theta_k, u_k) + G(x_k + 1)]}```.
                - ```G(k) = min(G, G_temp)```

        4. Ejemplo Minimal
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146230311-07ff9757-37d4-4d78-87b7-32a4aaa6d3bf.JPEG" height="400" width="width"/>
            </p>

    4. E.g., value iterations
        1. calculaciones de los iterations
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146230312-b1bcd921-93c9-439b-97e4-31fbc03db446.JPEG" height="600" width="width"/>
            </p>

        2. **Por que el cuesto es positivo, loop infinitivo no es la opcion optima.**

    5. Pero no queremos hacerlo a cada estado. Entonces tenemos "Real time dynamic programming":
        1. Inicializar cada estado con su distancia a gol
        2. while total error < THRE:
            1.Elige una ruta basado en epsilon-greedy
            2. por **todos los estados**:
                - ```G_temp(k) = min(uk) {E[L(x_k, theta_k, u_k) + G(x_k + 1)]}```.
                - ```G(k) = min(G, G_temp)```

    6. Por ejemplo
        1. Iteration 1
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146229772-39118d8d-d10e-4308-a228-2a5843efbd97.png" height="300" width="width"/>
            </p>

        2. Iteration 2
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146229770-13b2b4b4-9871-4247-b52c-0f58e3f465ac.png" height="300" width="width"/>
            </p>

        3. Iteration 3
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/146229762-a95d0bb0-ba90-4089-99e3-efd0ca9991c5.png" height="300" width="width"/>
            </p>

4. value iteration (VI) convergence [proof](http://www.cs.cmu.edu/afs/cs/academic/class/15780-s16/www/slides/mdps.pdf)
    1. this is called "undiscounted case". We need **all costs to be non-negative.** Then we know we won't have an infinite loop, since that way cost will be infinite. So we must have a finite solution, and finite state values.
    2. ```BV(xk)``` is the new value after an iteration. That <= a value given any uk.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146795620-044fd2ec-6868-44e7-81b5-a6ded0b7cb5e.JPEG" height="400" width="width"/>
        </p>

    3. Then because all costs are positive, from child state to parent state, child state cost must > any parent state cost * probability
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146795623-d2874c5a-5531-4000-8aed-2a2dd6f1add8.JPEG" height="400" width="width"/>
        </p>

    4. Then we know ```BV(xk)``` must be closer to ```V*(xk)``` than ```V(xk)```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/146796397-f1972cd6-f721-4a47-92e6-fde22ea23502.jpeg" height="300" width="width"/>
        </p>

========================================================================
## Model Predictive Control 
========================================================================
1. It's also known as "receding horizon control" (RHC). Receding horizon means "mvoing time horizon". So each step, you have to optimize cost that considers control effort, final state under disturbances and constraints. So before it was slow. But now there's code generation for RHC solvers.
    1. Model has system model (like F=ma) and problem model: (like min(dist))
    2. Prediction: what F is like in 3s? 
    3. Control: choosing the best policy (like choosing the best F at each time)
    4. Summary: we have an associate controller, a robust controller. Then we have a trajectory generator, which uses receding horizon (Predictive model) to minimize a cost (say SSE of all states.). No disturbace is considered here yet. Output = reference trajectory. Linear MPC and PSO (Particle Swarm Optimization)

2. Problem Model: final state and process
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/146976918-d1d1c1e9-2fa4-4ad3-a7ae-6a3257495e52.png" height="60" width="width"/>
    </p>

3. However, at each time, how to know the state? 
    1. zero order hold (discretization)
    2. polynomial
    3. neuro-network

4. Tools - non-convex optimization: Sequential Quadratic Programming (SQP), or Particle Swarming Opmization (PSO)
    
5. Para optimizar rapidamente, inventamos "tube based MPC", que hay 
    - un modelo matematico "nominal system" sin perturbaciones. 
    - Y anadiriamos un "associate controller" con una frequencia mas alta, para pelearse con las perturbaciones
    - Se llama "tube-based MPC" pq el funcionara siempre y cuando su error se quedaria en un rango (range)
    - Ademas, tenemos **matlab MPC toolbox** que puede generar codigo en C++
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147132760-c3bacb8d-2845-4329-9131-ffb1fc01d423.JPEG" height="400" width="width"/>
        </p>

8. En MPC, hay 4 pasos mayores
    1. Construir el modelo de prediccion. Time horizon
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147132761-c951128b-ced5-467a-9158-ecba89ce6dcb.JPEG" height="400" width="width"/>
        </p>

        - Representacion de matrices
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147132762-cfe32304-2673-44af-a645-094d4d235dd1.JPEG" height="700" width="width"/>
            </p>

    2. Establecer optimizacion: eso es la solucion analitica. **Aviso: for adding tracking reference signal r(t) at a given time, Bp becomes Bp-r(t)**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147132763-734631c6-8e1c-4e58-b614-2dff6309ce7a.JPEG" height="500" width="width"/>
        </p>

    3. Rosolver la optimizacion
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147132765-72ac2912-2c0c-428d-8e97-f5ad9acb3a98.JPEG" height="300" width="width"/>
        </p>

        - Nota: quadprog() solamente acepta ```Ax < b```. Entonces se necesita cambiar ```-```

    4. Recuperar la ruta: si hay una restriccion: a > -1, **Al principio** a < -1, pero (blando) soft constraints lo jala (pull) atras en vez de "no solution"
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147137371-ef6f382e-9e97-4303-91dc-d40c0ea670cf.png" height="400" width="width"/>
        </p>

    5. Nota: Hay overshoot pq queremos minimizar jerk total mientras

    6. Soft Constraints 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147373584-404d1c6b-f494-4a13-8abe-b1435ad42e07.jpeg" height="300" width="width"/>
        </p>

### JLT + MPC 
1. Jerk-Limited Trajectory (JLT)
    - Solving for the trajectory is very time consuming. Another way is to look at this as a Boundary Value Problem. **One efficient way is to use bang-bang control to generate optimum trajectories, then pick the highest scoring one**
        ![IMG_0322](https://user-images.githubusercontent.com/39393023/147393735-91378e16-f7e1-46d8-b149-ef36468b6ac6.JPEG)
    - jerk feels like changes in forces. 

2. JLT example
    1. Just a simple model, 3rd order integrator
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147393546-aef235e7-6320-40d7-bca9-7e76f70c7bf0.JPEG" height="500" width="width"/>
        </p>

    2. We can have bang-bang on jerk, whose length is deterimned by the time of acc
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147393549-3f0ea598-084e-41b6-9dbb-772d6ae4540d.JPEG" height="400" width="width"/>
        </p>

    3. One application is Safety Corridor: 
        1. from a to b plan a route
        2. Use binary search to find point where we can plan a route to C. 
        3. e.g., 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/147393550-537f5d67-b10b-44f5-94a7-32dbe0377035.JPEG" height="400" width="width"/>
            </p>

3. JLT + MPC
    1. Is local planning. costmap is built, cost is its distance to the closest obstacle. We generate a bunch of JLT trajectory as guess, then We will use the MPC's cost function to evaluate each trajectory. 
    2. How do we generate those traj? Use PSO (Particle Swarm Optimization). **PSO is a gradient-free optimization method**
    3. PSO: eventually, the particles will converge into a single point in (xy space)
    4. PSO algo
        1. initialize particles (theta), each particle is a guess of v and w of the end point of a trajectory, after time tf. ```(v,w)```initial value is random 
            - **Note: a particle is always a guess of parameters.**
        2. For each iteration: 
            1. For each particle: 
                1. given current ```v,w, current_pos``` and guess ```v,w```, generate a traj with 40 points ```(x,y)```
                    - A neuro-network can be used for prediction: ```[theta_init, theta_end, v_init, v_end]```
                2. get the cumulated cost of the trajectory
                    1. In costmap, the global goal is already represented by the cell with 0 cost. The cost also encompasses the distance to the nearest obstacle, like ```log(dist_to_nearest_obs))```. 
                    2. Therefore, the ```(v,w)``` with lowest cost must be collision free, and will lead to the goal
                3. If ```cost < cost*```, choose the traj as the best traj; if ```cost < historical_cost```, save the state of the current particle
                4. save the historical best cost and current global best velocity
            2. For each particle: 
                1. **get its direction to the particle as vf1, direction to its historical best as vf2, and current velocity vf3**, then ```vf =  rand1 * vf1 + rand2 * vf2 + rand3 * vf3```
            3. Move the robot using ```(v,w)``` for 0.1s

    5. Example: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/147393736-fa3a7ae7-03f3-4d75-888f-9e61bd07a93a.JPEG" height="400" width="width"/>
        </p>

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

6. Compliant control
    - Nice explanation: https://robotics-explained.com/impedancecontrol
