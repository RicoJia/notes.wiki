========================================================================
## Basics of the Basics 
========================================================================
### Node 
1. Example 1: Pub Sub
    - [CMakeList](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/CMakeLists.txt)
    - [package.xml](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/package.xml)
    - [test_pubsub.cpp](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/src/test_pubsub.cpp)
        1. logging_and_sleep
        2. pub_sub()
        3. sub_bind_spin
        4. test_server
        5. remap
    - [test_launch.launch](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/launch/test_launch.launch)
        - rosparam, param
    - [rospy example](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/scripts/motion_controller.py)
        - [another node](https://github.com/RicoJia/SLAM/blob/master/rico_gmapping/src/rico_gmapping/scripts/test_2d_scan.py) 
            1. private namespace
            2. latched topic (may not be a good idea for anything related to tf, because if your tf changes, the latched topic will be too old and will not be used)
            3. Publish laser scan msg
            4. launch a node
    - Additional Notes: 
        1. ```source devel/setup.bash```: contains project-specific env variables. There's a global ```source devel/setup.bash```
        2. double tab to auto complete rosservice call /service_name
        3. Function called by ros upon shutdown. Need to be called explicitly as ros doesn't call __del__ automatically? 
            - but after sending shutdown signal, we can close the queues and processes
            - rospy.on_shutdown(cb) calls cb after some objects get destructed
            - [object_tracking](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/scripts/object_detection/object_tracking)

    - message_filter? 
        - The tf::MessageFilter will take a subscription to any ros Message with a Header and cache it until it is possible to transform it into the target frame. Once data is ready, you can transform it to ```target_frame_```. 
        [see tutorial](http://wiki.ros.org/tf/Tutorials/Using%20Stamped%20datatypes%20with%20tf%3A%3AMessageFilter)  

2. Launch File 
    1. [rjje_arm launch file](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/launch/rjje_arm.launch)
        - node name 
        - ```roslaunch --wait``` will wait for a roscore to come up
    2. [demo.launch](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/launch/demo.launch)
        - include other launch files
        - arg, default
    3. [object_tracking](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/scripts/object_detection/object_tracking)
        - get ros param

3. [test_tf.cpp](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/src/test_tf.cpp)
    - Affine Transforms 
    - [tf used in icp project](https://github.com/RicoJia/SLAM/blob/master/rico_gmapping/src/rico_gmapping/include/rico_gmapping/icp_svd.hpp)
        - Convert ```Eigen::Affine3d``` to ```tf::Transform```: 
        - publish "static" transform
    - publish anything related to tf periodically, do not use latched topic
    - Tf2, lookup transform, what's improved  

4. Laser Scans 
    - [Basic Parsing](https://github.com/RicoJia/SLAM/blob/master/rico_gmapping/src/rico_gmapping/tests/test_2d_scan_processor.cpp)

5. rostest
    - need roscore, but don't need rostest: upper level
        - load_params.test go into launch
    - nice explanation [](https://www.theconstructsim.com/ros-5-mins-054-unit-test-loading-ros-param/)
    - rostest is 100% compatible with roslaunch

6. file structure of a package that goes into python space, ROS Python Package: http://wiki.ros.org/rospy_tutorials/Tutorials/Makefile
    ```
    ros_utils/setup.py -> scripts as the src folder
    ros_utils/scripts/SimpleRoboticsPythonUtils/__init__.py
    ros_utils/scripts/SimpleRoboticsPythonUtils/OtherFiles
    ```

7. printing
    - enable ros debug: you have to specify a rosconsole config file, then export it to `ROSCONSOLE_CONFIG_FILE`. 
    [debug print set up](https://github.com/RicoJia/The-Dream-Robot/blob/dream_gmapping/src/dream_gmapping/tests/dream_gmapping_ros.test)

### Misc Commands 
1. see all ros commands ```export | grep ROS```
2. rosbash commands (defined in setup.bash)
    ```bash
    roscd package
    rospack list
    rospack find
    # see contents of a package 
    rosls sensor_msgs

    # Ros bags, <space> for pause
    rosbag play bag

    # Ros topic 
    rostopic bw /topic #see bandwidth
    ```
    - image topics rosbag are slow, they may cause topics not being able to receive the full messages/

========================================================================
## Navigation
========================================================================
1. [gmapping](https://github.com/RicoJia/SLAM/blob/master/rico_gmapping/src/rico_gmapping/development_notes.md)
    - base_scan 
    - 2d lidar 
    - map msg
        - Error subscribing: Character [ ] at element
    - scan_matching: 
        1. for every beam in observation, get the end point (x,y), then in the existing map, find nearest obstacle? and calculate the likelihood of that point being an obstacle, which is gaussian()

2. [minimal_example](https://github.com/RicoJia/3D_Motion_Planning-/tree/master/2d_planning_playground/src/costmap_plugins)
    - [Gmapping page](http://wiki.ros.org/gmapping)

========================================================================
## Moveit  
========================================================================
1. move group [讲解](https://blog.csdn.net/qq_26565435/article/details/90246367)　
    - ROS 中文版 https://www.ncnynl.com/archives/201610/947.html
    - Action Server Example: https://github.com/arebgun/dynamixel_motor/blob/master/dynamixel_controllers/src/dynamixel_controllers/joint_trajectory_action_controller.py
========================================================================
## Gazebo 
========================================================================
1. URDF
    1. How to spawn a model separately, [see code](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/launch/launch_gazebo/gazebo.launch)
    2. Xacro example [see code](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/urdf/rjje_arm.xacro)
       1. meshes might be mis-scaled, because of unit setting when created. so do ```<meshscale="0.01 0.01 0.01">``` under xacro
       2. multiply everything in ```origin_xyz``` is difficult. [See here](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/urdf/definitions.xacro)
       3. use ```xacro property``` as a parameter
       4. 
2. load a world: ```gazebo worlds/pioneer2dx.world```
3. spawn a model ```gz model -f rjje_arm.xacro.urdf -m "rjje_arm"```. Note that gazebo uses libsdformat, which can read both SDF and URDF files
   1. There might be problems?

4. ROS Controllers
    1. Types
        1. effort - output is torque
            - input: joint position, velocity, etc.
        2. joint_state
        3. **position controller** ``` sudo apt-get install ros-noetic-position-controllers```
        4. velocity controller
        5. joint_trajecotry
    2. Hardware interface
        - URDF: need gazebo ros_control, transmission
        - config: joints (j1, j2), type (controller position), etc.
        - launch file: controller manager, 
    3. Setup
       1. [controller.yaml](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/config/rjje_arm_gazebo_controller.yaml)
       2. [control.urdf](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/urdf/ros_control.xacro) 
       3. [gazebo_launch](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/launch/launch_gazebo/gazebo.launch)
    4. api
       1. ```rostopic pub /joint_2_controller/command std_msgs/Float64 "data: -1.0"```

========================================================================
## Object Detection 
========================================================================
1. Yolo, [see code](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/scripts/object_detection/yolo_detect.py)
2. Pointcloud2, Image: [see code](https://github.com/RicoJia/Fun_Projects/blob/master/RJJE_Arm/rjje_arm_ws/src/rjje_arm/scripts/object_detection/object_tracking)

========================================================================
## Docker 
========================================================================
1. Behavior Tree: example for Docker + makefile: [see code](https://github.com/sea-bass/turtlebot3_behavior_demos)
    - You can specify files for building: ```docker build -f```
2. with GUI: [see link](http://wiki.ros.org/docker/Tutorials/GUI)
    - ```xhost +local:root # for the lazy and reckless``` letting all apps running as root to access xserver. Vulnarable as a malicious app can display something on the screen. 
