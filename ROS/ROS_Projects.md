========================================================================
## Image Processing 
========================================================================
1. you need to download 
    ```bash
    sudo apt install ros-melodic-usb-cam
    sudp apt install ros-melodic-libuvc-camera
    ```

2. To see the raw image: 
    1. streaming thru /dev/video0
        ```bash
        rosrun usb_cam usb_cam_node _pixel_format:=yuyv             
        ```
    2. to view in rviz
        ```bash
        #This is your camera topic.
        rosrun image_view image_view image:=/usb_cam/image_raw      

        # rviz -> add image (not camera), then select topic. Camera displays image in a frame, in /tf. So you need fixed frame, and /tf

        #rqt_image_view, select topic. 
        ```
3. TODO? cp udev rules for what? 
    ```bash
    sudo cp 80-uvc-sys76.rules /etc/udev/rules.d/
    sudo udevadm control --reload
    sudo udevadm trigger
    ```

3. roslaunch me495_image_processing something.maybe you need to remap cam name. Also you need to run the bridge for seeing the image proesssing node, so run the bridge node. 

5. image pipeline: activate then process the image together. **Applies to point clouds and stereo vision** 
    1. camera calibration package. Tutorals - [checkerboard](http://wiki.ros.org/camera_calibration/Tutorials/MonocularCalibration), [package](http://wiki.ros.org/camera_calibration). purpose: **finds the intrinsic parameters, using checkerboard and openCV?** 
        1. ```publish to /camera_info``` 
        2. image_proc
            purpose: camera lens will distort image, and this will rectangularize the image
            1. subscribe to raw image and camera_info
            2. publishes: 
                ```
                image_mono: A monochrome unrectified image
                image_rect: A monochrome rectified image
                image_color: A color unrectified image. These images are de-omsaiced (that is it accounts for the rgb pixel pattern of the camera)
                image_rect_color A color rectified image.
                ```
    2. depth_image_processing: process depth image. RGBD image each pixel has a depth info: how far light has to travel to hit something. Used to make point clouds. 
        
    3. Sublimentary tools
        1. image transport can compress image. Republish feature is pretry good, 
        2. [web video server](http://wiki.ros.org/web_video_server). if your robot is interacting with web, this will be helpful. 
            
    4. OpenCV: 
        1. [CV bridge](http://wiki.ros.org/cv_bridge) run this in ros
        2. [open_CV apps](http://wiki.ros.org/opencv_apps): different algos on opencv
        3. [Image geometry](https://wiki.ros.org/image_geometry): convert bw pixel coords and other frames? 
        

========================================================================
## Turtlebot3
========================================================================
1. Concepts
    1. give an estimated pose in the occupancy map 
        1. (on Rviz, it's 2D estimate pose). THis is the map you see on Rviz. 
        2. the robot uses laser scan to "see" its surroundings. This is the laser scanned map, 
        3. you can use the teleop node to move the robot back and forth and see the surrounding, and the robot will estimate its pose. 
        4. terminate teleop node
    2. run the navigation node: 
        1. the navigation node will plan the path for you. even if an obstacle suddenly appears, it will avoid it.
    3. decipher a map: ```/map``` publishes ```/Nav_msgs/OccupancyGrid```. 1 means occupied,0 is free,and -1 is unknown. 

2. Implementing a laser scan
    1. range should be slightly over the max. TODO? Why?
    2. Laser scan simulation: laser scan frequency went up to 40 hz.. then the robot in Rviz doesn't move at all!  A: because the previous process wasn't killed properly

3. actionlib api
    1. you can set time out on this
        ```python
        self.client.wait_for_result(tim    eout=rospy.Duration(5))
        ```

========================================================================
## Raspberry Pi
========================================================================
1. we copy only the install folder to raspberry pi. SO MAKE SURE YOU INSTALL ALL YOUR NODES PROPERLY!!!
2. Ros_serial
    - **A driver that directly allows an Arduino, STM32, Xbee, Teensy to publish!**
    - rosserial_python is the one to use rosserial, not c++, because c++ is not complete! Also, the opencr uses rosserial_python for what? 
    - Play sound: 
        ```bash
        rosrun rosserial_python serial_node.py _port:=/dev/ttyACM0 _baud:=1000000 
        rostopic pub /sound turtlebot3_msgs/Sound "value: 2"
        ```
     - you need rosserial's serial_node to be launched on turtlebot3!!. So you can play sounds on it, etc, using OpenCR

3. Overall Guidelines
    1. all data should be visualized!!
    2. rosmaster: on our computer
    3. roslaunch : **use machine tag** to start nodes on the machine. 
    4. local hostnames will be resolvable. using ROS_MASTER_URI=http://RicoSUPERMACHINE:11311
        - what is host name resolution?? - hostname resolution is conversion from assigned hostname to an IP address. 
    5. No rviz, no rqt_plot on turtlebot!!
    6. ```install sudo apt install docker.io```, not docker!! (a whole separate file system, for arm systems)
        - then you use ./arm catkin_make in your WORKSPACE to create separate arm_install, arm_devel, arm_build, 
        - then you use the rsync command to copy arm_install to the turtlebot home. 


Finally, do sudo reboot to reboot the computer to get rid of the ros processes. 

4. Connection
    1. connect to matt's office TURTLENET, pwd: NU-TURTLE
        ```
        User account password: navigation
        turtlebot will overwrite the previous code.
        ```

    2. how to ssh into the robot:  
        - ```ssh -o 'HostKeyAlgorithms=ssh-rsa' 'student@turtlebot4'``` 
        - If you are connected to the same turtlebot, you can ping each other's computer by name ("SUPERMAHCHINE, etc")
        -  you only need to copy this key once. once you've done so, you can just do ssh student@turtlebot4

    3. where is roscore running? 
        ```
        $export ROS_MASTER_URI=http://RicoSUPERMACHINE:11311   (you can set it to $export ROS_MASTER_URI=http://turtlebotX:11311 as well, but you need to specify "address" in launch file to be localhost)
        ```
        - you can't catkin compile code on turtlebot 1 cuz raspberry pi is too slow. 
        - If you don't do export, ROS_MASTER_URI by default is http://localhost.11311, which will make turtlebot go to itself. 
        - **Do this on BOTH YOUR COMPUTER AND YOUR ROBOT!** 
            - OTHERWISE NODES LIKE robot_state_publisher will have trouble finding where to print. 

    4. roslaunch file
        1. You can launch your launchfile either on computer, or robot. so you need to specify
            ```xml
            <machine name="local_from_turtlebot" address="localhost" env-loader="/home/student/install/env.sh"/>    //for launching launchfile on turtlebot
            <machine name="remote_from_pc" address="turtlebot4" env-loader="/home/student/install/env.sh"/>         // for launching on your computer
            ```
        2. define machine tag, and specify env-loader (env bash file to specify all environment variables)
          ```xml
          <machine name="foo" address="foo-address" env-loader="/opt/ros/fuerte/env.sh" user="someone"/>
          ```
        3.start your node like this.  
          ```xml
          <node machine="foo" name="footalker" pkg="test_ros" type="talker.py" />
          ```
   5. CMakelists - install all your config and launch files: 
        ```cmake
        install(DIRECTORY launch/ DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/launch)   
        ```
   6. Copy all your stuff over
       ```bash
       rsync -av --delete . student@turtlebotX:/home/student/ws 
       ```
       1. rsync will only copy things that are different from the last time.       
       2. -a is all directories and permissions. 
       3. -v is verbosity
       4. --delete: delete everything that's not present in the source
       5. ```rsync -av --delete arm_install/ student@turtlebotX:/home/student/install```: copy arm_install on your computer to home/student/install. So you can use the same thing with other directories. 
   7. cross compilation. Compiling code on Raspberry pi is slow! we need to x86-x64 to armhf
        ```cpp
        in the basic workspace (same level as build, install), do 
        ./arm catkin_arm install
        ```
   8. If you choose to run launchfile on your host computer, you should run roscore, then run your launchfile. 
   9. copying a file from one computer to another thru ssh:
      ```cpp
      rsync -av --delete coffee_bot/controls/ pi@10.0.1.78:Desktop/controls
      pi@ip_address already directs you to the home directory of the computer. 
      ```


========================================================================
## Moveit
========================================================================
1. Concepts
    1. Moveit's IKfast is only good for serial robots. 
    2. groups: groups of links, joints that will be planned for. 
        - tip link: last link in the chain
        - base link: parent link of the first link of the chain    
        - end effector: connected to parent links ONLY thru fixed joints. 
    3. virtual joints: like the planar joint a robot car is attached to. 
    4. Passive joints: like a caster
    5. self collision matrix: which links do not need to be checked for collision
    6. robot poses: home position of the robot arm. 

2. setup 
    1. how to setup ik_fast? 
    2. fixed joint? 
    3. interface with gazebo
    4. use chain as much as possible, someone said collection of joints might crash more easily. 
    5. choose end-effector's parent link to be end effector, if the joint is too chunky to make the robot visible!

3. modified file lists: 
    1. ros_controllers.yaml
    2. ros_controllers.launch
    3. demo_gazebo.launch

3. moveit programming: 
    1. get current pose
        ```cpp
        // get forward kinematics
        robot_state::RobotStatePtr kinematic_state (move_group.getCurrentState());

        const Eigen::Affine3d &end_effector_state = kinematic_state->getGlobalLinkTransform("end_effector");

        /* Print end-effector pose. Remember that this is in the model frame */
        ROS_INFO_STREAM("Translation: " << end_effector_state.translation());
        ROS_INFO_STREAM("Rotation: " << end_effector_state.rotation());     //theta = 0.61, 2
        ```
    2. IK issue: KDL is not good for DOF < 6, IK_fast is not so much better either. try write your own". [See this post](https://answers.ros.org/question/242507/moveit-cant-plan-to-a-pose-goal/)

