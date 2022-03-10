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
    - Additional Notes: 
        1. ```source devel/setup.bash```: contains project-specific env variables. There's a global ```source devel/setup.bash```
        2. double tab to auto complete rosservice call /service_name

2. TF
    - [test_tf.cpp](https://github.com/RicoJia/notes/blob/master/examples/ros_examples/src/test_pkg/src/test_tf.cpp)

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
    ```

========================================================================
## Navigation 
========================================================================
1. [gmapping](https://github.com/RicoJia/SLAM/blob/master/rico_gmapping/src/rico_gmapping/development_notes.md)
    - base_scan 
    - 2d lidar 
    - map msg
        - Error subscribing: Character [ ] at element


