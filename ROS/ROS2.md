========================================================================
## ROS 2
========================================================================
1. On windows docker might be easier. WSL: windows Subsystem for Linux
2. foxy is long term release, 2020 -2023, Galactic, like a new features are rolling out into it. Foxy 
3. New features
    1. Behaviour tree (more flexible than state machines)
        - in ROS 2 we're coding behaviours for robot arm...
        - [Basics of behavior tree](https://www.behaviortree.dev/)
        - finally, we got simple commander API
    2. Planners as ROS2 Actions
    3. Recovery behaviours as ROS2 actions
    4. Lifecycle Nodes for systematic launch
        - state machine
        - structural pattern, like you have to attach callbacks to configure a node, so the node will be configured, active, finalized. 
3. ROS 2 Structure https://medium.com/software-architecture-foundations/robot-operating-system-2-ros-2-architecture-731ef1867776
4. Moveit - sdf for multi-linkage
    - Gazebo 
    - vs Unity?
5. Do we have a unified planning platform for robot arm and mobile platform navigation? (full rewrite)

