1. Neato Robot: Camp Peavy, can get a docking station: https://www.servomagazine.com/magazine/article/neato-ros-robot-navigation
    https://github.com/cpeavy2/botvac_node 
    camp@camppeavy.com 

========================================================================
## Create and Build Packages
========================================================================
0. [Good read on Basics](https://linklab-uva.github.io/autonomousracing/assets/files/L04.pdf)
1. Create Packages
    1. before catkin build, catkin make, source /opt/ros/noetic/setup.bash
    2. catkin_cretae_pkg pkg_name dependencies (like rospy, roscpp).
        - ```catkin_create_pkg beginner_tutorials std_msgs rospy roscpp``` for dependent packages
    3. ```catkin_make --only-pkg-with-deps <target_package>``` 

2. ros package Basic Structure 
    1. src(one workspace) -> multiple packages(no nested packages) -> each package has one package.xml and Cmakelist.txt. 
        - ROS only thinks of a directory with package.xml and CMakelists.txt as a package. So you can group different packages however way you want, and they can be repos. 
    2. you have devel, src, build. devel is where libraries, executables go. build is where cmake and make are called to configure packages. 
    3. Dependency check: 
        1. ```rospack depends1 pkg_name``` (first order dependencies)
        2. ```rospack depends pkg_name```(all dependencies)

3. Build
    1. run catkin_make
        - In python, Cmakelist is only for installing dependencies. So your code works if you don't have everything installed. However, in C++, you compile first. 
    2. ```source ~/catkin_ws/devel/setup.bash``` 

### package.xml

### CMakelists.txt
1. After you move your pakcage to another place, or simply change its name, you need to catkin_make it. CMakelist wont match

### Misc
1. Workspace
    1. where you run a project, with multiple packages.  ```source devel/setup.bash``` - overlay current workspace on top of other, adding the current package path to the ```$ROS_PACKAGE_PATH``` 
    2. check current workspace: ```$echo $ROS_PACKAGE_PATH``` needs to be current_workspace:root workspace
    3. Workspace overlaying: using dependencies from multiple workspaces. **Useful when making a newer version of a package. Just source setup.bash** 

2. Basic Structure: 
    - build: CMake is invoked with cached info. 
    - devel: built targets. 
    - ```catkin clean``` cleans the entire build and devel space. 
    - src
        - config
        - include/package_name
        - launch
        - src
        - test (unit/ROS tests)
        - package.xml (**MUST INCLUDE IN catkin-compliant packages**)
        - CMakeLists.txt - to be put into CMake Build System
        - package_name_msgs
            - action
            - msg
            - srv
========================================================================
## Nodes 
========================================================================
### Basics
1. shut down ros with signal ```rospy.signal_shutdown("Action Ser    ver not Available!")```

2. ```rosrun pkg_name node_name```	
    -  Remapping: ```rosrun turtlesim turtlesim_node __name:=my_turtle```
    - rosnode kill node_name can kill a node. 

3. ```rosnode info```
4. To make your python file to be ros file, 
    1. **no .py**, cuz in linux suffix doesnt matter
    2. ```shbang #!/usr/bin/env python``` 
    3. ```chmod 775 node``` 


========================================================================
## Publisher,  Publisher, Topic
========================================================================
### Subscriber
1. simple subscriber:
    ```cpp
    ros::Subscriber pose_sub;
    pose_sub = nh.subscribe("/odom", 1, &RealWaypoint::sub_callback, this);
    void RealWaypoint::sub_callback(const nav_msgs::Odometry& msg){}
    ```
2. get info from array: use iterator. 
    ```cpp
    for (auto i = msg.landmarks.begin(); i!= msg.landmarks.end(); ++i){
        nuslam::Landmark landmark = *i;
        std::cout<<landmark.range;
    }
    ```

### Publisher
1. queue_size: if in a burst, choose large number; if just one message at a time, queue size should be small


### Topic
1. Command line tools
    ```bash
    rotopic - hz
    rostopic list -v: verbose list	 
    rostopic pub : publish a rostopic. 
    ```

2. ```rqt_plot```:
    1. ```source setup.bash; rosrun rqt_plot rqt_plot``` 
    2. then, you add exact msg (name/subfields)to it. you can check the name by rostopic echo
    3. if the topic you specified does not exist **when you launch**, then it will not show that topic and you will have to manually select it.
    4. Launch it in launchfile
        ```xml
        <node name="pos_vel_plot"
              pkg="rqt_plot"
              type="rqt_plot"
              args="/turtle1/pose/theta /turtle1/pose/x /turtle1/pose/y" />
        ```

3. 当你要publish 或subscribe 一个topic 的时候，如果error msg 说```list object doesn't have properties aaa```, try using list indexing. 
    - ```gazebo/model_states``` 是个list， 所以你要用list indexing： 
        ```yaml
        name: [ground_plane, asphalt_plane, jersey_barrier, jersey_barrier_0, cardboard_box, cardboard_box_0, cardboard_box_1, ddrive]
        ```


### Tips and Errors
1. Ros_publish and subscriber should be in the same call back function. 1. code is simpler 2.single thread.
2. ```boost::bind``` and passing extra arguments into a callback function. (boost::bind "binds" arguments to functions. )
    - example 
        ```cpp
        bool update_grid_map_data(std::vector<int>& data, prm::update_grid_map_data::Request& req, prm::update_grid_map_data::Response& res) {
            return true;
        }
        std::vector<int> grid_map_data = grid_map.get_data(); 
        ros::ServiceServer srv = nh.advertiseService<prm::update_grid_map_data::Request, rm::update_grid_map_data::Response> ("update_grid_map_data", boost::bind( &update_grid_map_data, grid_map_data, _1, _2));
        boost::bind(&omnid_group_planning::Omnid_Group_Planner::subCB, this,_1));
        //_1, _2 are placeholders; 
        // you need to declare type <prm::update_grid_map_data::Request, prm::update_grid_map_data::Response>
        ```
    - TODO: can we use ```std::bind``` as well?


========================================================================
## ROS Messages
========================================================================
1. Motivation: it's a schema, like proto! So it generates code in python/c++ for msgs. it's in msg folder
    - supports **simple data types**. int, float... but also array/vector. 

2. Command Line Operations
    ```bash
    rosmsg show -- check msg composition
    ```

### Create a Message
1. msg file
    ```yaml
    #MyMessageType.msg

    Header header;
    SomeExtraInfo info
    IntMultiArray theUnderlyingData
    ```
    -	Special type: header, contains time stamp and coords

2. add to ```package.xml``` so code can be generated.
    ```xml
    <buildtool_depend>catkin</buildtool_depend>
    <build_depend>message_generation</build_depend>
    <exec_depend>message_runtime</exec_depend>
    <depend>geometry_msgs</depend>
    ```
    - You need build_depend only for messages in another package

3. add to Cmakelist.txt:
     ```cmake
     # catkin combines all your projects into one, and without this your code may run fine if a previous proj has it. But it will break!!!
     find_package{message_generation}		

    # export runtime dependency	
    catkin_package(CATKIN_DEPENDS message_runtime

    add_message_files(
      FILES
      Your_MSG_File.msg	#			  #FILES is just CMake syntax.
    ))

    generate_messages(		#make sure this func is called
      DEPENDENCIES
      std_msgs
    )
     ```

4. Code
    1. ```std_msgs```: contains all the basic message types, int, float, Float64MultiArray, etc. even has std_empty. 
    2. Native conversion b/w arr and vector. 
		    ```cpp
		    int32[] arr = std::vector<int>; 
        std::vector<int> = int32[] arr;  
        ```

5. ```catkin_make install``` 
    - Now c++ code is generated here, ```~/catkin_ws/devel/include/beginner_tutorials/```, python in ```~/catkin_ws/devel/lib/python2.7/dist-packages/beginner_tutorials/msg``` 



### Common Errors and Tips for Messages 
1. ```Vector3``` does not use ```[]```. you should do msg.property

2. latched msg will be saved and sent to any subscriber that connects in the future. 


========================================================================
## ROS Services
========================================================================
1. Motivation: 1-1 communication, once you give it arequest, you get a response with persistent connection. 
2. Command Line Basic Operations
    ```bash
    SOURCE THE DEVEL SPACE!
    rosservice list

    rosservice type /service_name 
    # if it's std_srv/empty, means it doesn't need argument, and nothing returns. Other wise, check the detailed type by

    rosservice type /service_name | rossrc show. 

    # call a service. Note that for each argument, you need space, instead of 
    rosservice call /service_name

    # Make sure ROS can see it
    rosservice type spawn | rossrv show
    ```

### Calling a Service from Code
1. check what goes into a message 
    ```bash
    rostopic pub topic_name, then hit double tab  
    ```
2. In Python Create a message
    ```python
    duration_msg = Duration()       #Duration is the comes from std_msgs Duration
    duration_msg.data.secs = sleep_time #data is the field
    duration_msg.data.nsecs = 0           
    ```
3. Python Call Service
    ```python
		#serviceproxy returns an object that you can call. 
    self._tele = rospy.ServiceProxy(self._mark + "/teleport_absolute",TeleportAbsolute)

		# the serivce name is "mark/teleport_absolute", and TeleportAbsolute is the rosservice type. TeleportAbsolute.srv is in the roaming_turtle folder	
    self.teleport1(x = init_pos[0],y=init_pos[1],theta = init_heading)
    ```

### Creating a Service In Code
1. Make your own service 
    1. create srv folder, 
        1. Create ```.msg``` 
            ```yaml
            geometry_msgs/Twist twist
            ---
            TurtleVel tvel      #unit8 off is used for boolean values
            ```
        2. Create ```.srv```, composed of request and response types.
            ```yaml
            int64 A
            int64 B
            ---
            int64 sum
            ```
    2. In main file:
        ```python
        from turtle_control.srv import VelTranslate, VelTranslateResponse
        self._srv = rospy.Service("vel_translate", VelTranslate, self.from_twist)   #callback function

        ...
        def from_twist(self): 
            if req.twist.linear.y != 0.0 
                return None
            else:`
                return VelTranslateResponse(TurtleVel(linear = req.twist.linear.x, angular = req.twist.angular.z))
        # You don't have to set every single value, cuz there're default values
        ```
        - cpp
            ```cpp
            #include Service_Name, Service_NameResponse
            ```
    3. in your Cmakelist file, 
        ```cmake
        find_package(catkin REQUIRED COMPONENTS
				  roscpp
				  rospy
				  std_msgs
				  message_generation
				)
        # Note that message_generation is also needed here!

        add_service_files(
           FILES
           VelTranslate.srv
        )

        # make sure your srv is compiled before linking: 
        add_dependencies(executable ${project_EXPORTED_TARGETS})
        ```
    4. ```package.xml```
        ```xml
			  <build_depend>message_generation</build_depend>
			  <build_export_depend>message_runtime</build_export_depend>
			  <exec_depend>message_runtime</exec_depend>
        ```
 
### Common Errors for Service
1. if you intend to return nothing, you should return std_srvs.Empty. Returning none or not returning will trigger error. 
2. You also need the full ros msg stuff - service is built on top of ```msg```
    ```python
    # Python
    from std_srvs.srv import Empty.srv
    
    #in Cmakelist
    find_package(catkin REQUIRED COMPONENTS geome try_msgs message_generation std_srvs)
    generate_messages(DEPENDENCIES geometry_msgs std_msgs std_srvs)
    #在add_message_files、add_service_files宏之后必须加上这句话，用于生成srv msg头文件/module，生成的文件位于devel/include中
                    
    catkin_package(CATKIN_DEPENDS geometry_msgs message_runtime std_msgs std_srvs) # catkin宏命令，用于配置ROS的package配置文件和CMake文件

    # package.xml: 
    <depend>std_msgs</depend>
    ```


========================================================================
## ROS Action
========================================================================
1. Purpose: long services can be stopped. [link](http://wiki.ros.org/actionlib#Overview)
    - actionlib API is  used for implementing an action server, or use an action client that depends on actionlib) 
2. Structure: action server + action client, with goal, feedback, and result
    - goal: move_base, go to that destination! Laser_scanner: tilt to that angle!
    - feedback: we're at this location sir.
    - result: turtle has moved to this location! laser scanner is tilted AND THIS IS THE LASER scanned file!

### Create a ROS Action
1. build ```./action/DoDishes.action``` 
    - similar to service, but 6 messages are generated! one on the client, one on the server.
    ```yaml
    # Define the goal
    uint32 dishwasher_id  # Specify which dishwasher we want to use
    ---
    # Define the result
    uint32 total_dishes_cleaned
    ---
    # Define a feedback message
    float32 percent_complete
    ```
2. CMakelist
    ```cmake
    find_package(catkin REQUIRED genmsg actionlib_msgs actionlib)
    add_action_files(DIRECTORY action FILES DoDishes.action)
    generate_messages(DEPENDENCIES actionlib_msgs)
    ```

3. ```package.xml```
    ```xml
    <build_depend>actionlib</build_depend>
    <build_depend>actionlib_msgs</build_depend>
    <exec_depend>actionlib</exec_depend>
    <exec_depend>actionlib_msgs</exec_depend>
    ```

4. Python example simple client: 
    ```python
    import roslib
    roslib.load_manifest('my_pkg_name')
    import rospy
    import actionlib

    from chores.msg import DoDishesAction, DoDishesGoal

    if __name__ == '__main__':
        rospy.init_node('do_dishes_client')
        client = actionlib.SimpleActionClient('do_dishes', DoDishesAction)
        client.wait_for_server()

        goal = DoDishesGoal()
        # Fill in the goal here
        client.send_goal(goal)
        client.wait_for_result(rospy.Duration.from_sec(5.0))

    ```

5. Launch
    ```bash
     roslaunch pkg_name node_name arg:= something 
     #or if arg is private (so in launch file it's ~, here it's _)
     roslaunch pkg_name node_name _arg:= something 
    ```


========================================================================
## Launch Files
========================================================================
### Xml Basics
1. Xml file is indentation-insensitive
2. Syntax: **Don't forget to include / at the end!** 
    ```xml
    <node name = "roaming_turtle" pkg="turtlesim" type="turtlesim_node"/>. 
    ```
3. namspace: like **directories**. **they can be nested**.
    1. it's relative naming - names will be prepended with namespace
        ```xml
        node1 resolves to /workspace1/node1
        topic1 resolves to /node1/topic1
        ```

    2. global names: with ```/``` 
    3. private name: specific to only one node.
        ``` bash
        ~topic1 resolves to /namespace1/node1/topic1
        ```
    4. **Always use relative names in your code, so you can have two nodes with the same code, but different parameters.** 


6. launch file should have ```<?xml version="1.0"?>``` so vim will recognize this

### Launch File Fields
0. Launch file ```roslaunch rjje_arm rjje_arm.launch```

1. You need to source the workspace before using $find$ in launch files
    - ```$(find pkg)```: useful for finding a package, but again you need to source it!

2. ```<include>```: include another launch file
3. ```<group>```: group nodes together, so you can apply the same settings on them. 
    1. Use: assign name space to a group of nodes
        ```xml
        <group ns="threes">
        ```

4. ```<machine>```: specifies a remote machine, which nodes will run upon
    1. in command line, 
        ```bash
        export ROS_MASTER_URI=http://host_name:11311/
        ``` 
    2. Specify Name
        ```xml
        <machine name="local_from_turtlebot" address="localhost" user="student" env-loader="/home/student/install/env.sh"/>
        ```

5. inside```<node>``` 
    1. The order in which nodes start is non-deterministic. 
        - **All launch files are launched before the nodes are launched in the launch file**. 
        - so **these params are launched before the node is launched.** 
    2. **use different namespaces** if two nodes have the same name. 
          ```xml
        <group ns="turtlesim1">
            <node pkg="turtlesim" name="sim" type="turtlesim_node"/>
        </group>
          ```
    3. if the node dies, the whole roslaunch is terminated. 
    4. ```<node pkg="usb_cam" type="usb_cam_node" name="cam1" required="true" output="screen">``` 
        - executable file name is type, 
        - name is the base name (relative name) of the node. 这样你这个topic 里所有的topic, service,等　都叫/cam1/something
        - ```output=screen```error message will be sent to screen. otherwise, output = "log", error message will be sent to log.  This is important if you want to output msgs to screen. 


6. remap: 
    - change the name of your node, etc. from command line
        ```bash
        $ rosrun turtlesim turtlesim_node __name:=my_turtle
        ```
    - remap private name even inside <node>
        ```xml
        <node name="ekf_and_odometer" type="ekf_and_odometer" pkg="nuslam >
                 <remap from="~set_pose" to="/Odometer/set_pose"/>
        </node>
        ```

7. ```<env>```: set environement variables for nodes.
    - ```$(env ENVIRONMENT_VARIABLE)$```   Expands the environment variable


#### Pass Args
1. ```<arg>```: specify arguments, which can be used in command line.```$(arg myarg)```: expands myarguement

    1.  set up an argument and its doc. In lauchfile, 
        ```xml
        <arg name="up" default="true" doc="Launch the count up node if true"/>       
        ```
    2. Appplication: conditionals 
        ```xml
        //example 1
        <group if="$(arg foo)">
            ... 
        </group>
        <param name="foo" value="bar" unless="$(arg foo)" />  

        // example 2
        <node pkg="counter" type="count_down" name="up" if="$(arg up)" />
        ```
    3. Application: argument for next included arg: 
        ```xml
        // example 3 - arg
        <include file="$(find darknet_ros)/launch/darknet_ros.launch" >
            <arg name="image" value="/cam1/image_raw"/>
        </include>
        ```

2. use <param>: set individual parameters on **the parameter server**.
    1. in launchfile, inside the corresponding node section,
         ```xml
         <param name="~val" value="$(eval 2+2)"  type='double|bool|str|int'/>
         or <param name="landmark_mode" value="$(arg robot)"/>
         ```
    2. in code
        ```cpp
        nh2.getParam("val", val);
        ```
    3. ```rosrun pkg node _arg_name``` **should have _at the front, otherwise it is not recognized by ros**.
    ```cpp
    // in cpp
    nh2.getParam("arg_name", arg_name)
    ```


3. command line -> launch file -> node: (TODO: untested, used to pass args into nodes. )
    - launch file
        ```xml
        <arg name="use_default_grid" default='1'/>
        <node name=....>
           <param name="use_default_grid" value="$(arg use_default_grid)"/>
        </node>
        ```
    - cpp
        ```cpp
        nh2.getParam("use_default_grid",use_default_grid); 
        ```

6. evaluate args: ```$(eval <expression>)``` runs python code and expands the result. 
    ```xml
    $(eval arg('somearg') + str(arg('another_arg'))"
    ```


### Roslaunch Tricks and Errors
1. tricks
    0. Check doc of the arguments passed to the launch file
        ```bash
        $roslaunch me495_image usb_cam.launch --ros-args
        ```
    1. Check nodes being launched 
        ```bash
        $roslaunch me495_image libuvc_cam.launch --node       
        ```
    2. Check arguments passed to a node
        ```bash
        $roslaunch me495_image usb_cam.launch --args = /cam1
        ```
    3. Check if there are oterh launch files included
        ```bash
        $roslaunch me495_image usb_cam.launch --files
        ```
    4. Find which launch file starts this node: 
        ```bash
        $roslaunch me495_image usb_cam.launch --find /cam1
        ```


========================================================================
## Smaller Tools and Tricks
========================================================================
### Package Management
1. rosinstall file - include your own repository

2. download things: if its ```melodic```, you can use apt. turn all ```_``` turned into```-``` 

3. Wstool: for downloading packages from multiple repos.
    1. e.g: downloading from github
        ```bash
        wstool init #if path not specified, the rosinstall file should be in the same directory.
        cd src
        wstool set proj_name --git https://github.com:user/project.git   # downloading the package. \# here the local .rosinstall file will be replaced by the .rosinstall file on github.
        wstool merge -t src PATH_TO_ROSINSTALL_FILE  #merge in .rosinstall file
        ```
    2. making your own proj.rosinstall - so other ppl can pull using wstool
        1. change name to proj.rosinstall, then use Yaml to include local name, git name. [Link](https://docs.ros.org/independent/api/rosinstall/html/rosinstall_usage.html)
        2. put it up on github repo
    3. if there's another .rosintall file already, do wstool init something.rosinstall

### ROS Shortcuts
1. Ros Shortcuts
    1. roscd
        - ```roscd beginner_tutorials```
    2. Ros editor: rosed?
    3. Powerful combination:
        1. $rospack - providing info about packages. e.g,
            ```bash
            $rospack list |grep turtle # this will give you all items with turtle.
            ```
        2. roscd: cd to the directory of the pacakge, once it's you can see in

2. Rospack
		1. roscp: copy files from one to another repository, separate
        - ``` roscp [package_name] [file_to_copy_path] [copy_path]	#copy files from one package to another. ```

### Project Tools
1. 有个专门publish cmd_vel 的工具: teleop_twist_keyboard -> make twist msgs.  You need to control right on the terminal
    - ```rosrun teleop_twist_keyboard teleop_twist_keyboard.py```

2. Debugging tools: They link to warn, debug, fatal, etc. msgs 
    - ```rqt_console``` and ```rqt_logger_level``` always open concurrently on two different terminals. 
        - The order is from easy to severe, and only msgs above the level set in rqt_logger_level will show
	      - ```rosrun rqt_console rqt_console```	
		- use ```ROS_INFO_STREAM``` for debugging. (like ```ROS_INFO_STREAM("lol"<<"hahah");``` )


3. Diagnosis tool: roswtf, which checks for environment variables, etc. 


========================================================================
## Project Experience
========================================================================
1. Encoders
    1. test update only. - not matching using wheel_vel and wheel_pos. Reason: The odometer will just read absolute wheel position for pose. Solution: accumulate velocity. 
        - 【教训】use relative values for any possible asynchronized situation - starting at a different time, etc.
    2. the wheel encoder doesn't give non-zero initial value. So you have to initalize it.

2. Meeting with Matt
    1. writing a few lines at a time
    2. you can program without understanding the whole algorithm
    3. git: make small commits and restore from your previous stages. Commit things incrementally to a different branch.  -
    4. docstring - helps you organize thoughts, connecting nodes.
    5. naming: **be consistent with the math**, type out the math or
    6. breaking the math separately. minus sign.
    7. ask ppl for help and think about why.
    9. ReadME: Pay special attention to instructions, read them more carefully.

3. Terms
    1. semantics: it's the meaning of a command, not syntax. if you enter a command that semantically wrong, it doesnt make sense even if syntax is right. 

### Baxter
1. Connect to Baxter
    1. ```nmcli connection up Rethink``` 
    2. make sure you have ethernet connection to baxter
        1. go to set up wired connection in Settings -> Network -> wired settings.
        2. Profile name: Rethink, your Max address is 10.42.0.1, 255.255.255.0
        3. set it to manual, click add
        4. untick automatic launch in its settings.
        5. connect to Baxter using ethernet
        6. run $nmcli connection up Rethink
    3. To have your node running on Baxter, you must set environment variables:
        1. ```export ROS_MASTER_URI=http://10.42.0.2:11311``` 
        2. ```export ROS_IP=10.42.0.1``` so your own nodes know where to find the robot.

    4. write a bashrc file for this.
    5. Then you an run rqt_graph on this

2.  press E stop. then run script toreboot
3.  5 - 10 min to reboot
4. Manual mode: (zero-g ) ```rosrun baxter_tools enable_robot.py -e``` 

### rjje_arm
1. [servo testing](https://www.youtube.com/watch?v=Rp6VvvjSGSs)
    - [Raspberry Pi I2C config](https://learn.adafruit.com/adafruits-raspberry-pi-lesson-4-gpio-setup/configuring-i2c)
    - I2C Tool can scan I2C devices. Or SMBus devices (protocal based on I2C, a two wire communication) 
    - 
2. try to find the STL files, or make some STL files.
3. Jack plug
4. Vcc is positive for signal, V+ is the positive supply. 
    - switching directions will cause a lot of noise on the supply. 
    - may need a cap, like 470 uF for many motors.  
5. https://www.youtube.com/watch?v=1sSmTWue2Sw&t=2281s&ab_channel=HomeBrewRoboticsClub
6. upgrade Python 3.5 to python 3.7: 
    ```python
    wget https://www.python.org/ftp/python/3.7.0/Python-3.7.0.tgz
    tar -xf Python-3.7.0.tgz
    apt-get update
    apt-get install -y build-essential tk-dev libncurses5-dev libncursesw5-dev libreadline6-dev libdb5.3-dev libgdbm-dev libsqlite3-dev libssl-dev libbz2-dev libexpat1-dev liblzma-dev zlib1g-dev libffi-dev
    cd Python-3.7.0
    ./configure --enable-optimizations
    make
    sudo make install
    
    # creates a soft link, points to another file, like a shortcut in windows
    sudo ln -sf /usr/local/bin/python3.7 /usr/local/bin/python3

    sudo reboot
    python3 --version
    ```
    - https://samx18.io/blog/2018/09/05/python3_raspberrypi.html
    - https://www.raspberrypi.org/forums/viewtopic.php?t=291310

### Project Ideas
1. sambot for ros2
2. v4l2 driver
3. slamtec: has package: 
object detection: Tiny yolo v4: 60 objects. Open veno: intel's visual surface. Movidia chips.
4. carla: reinforcement learning environment. Coach is another one

========================================================================
## General Errors
========================================================================
1. no module named 'yaml':   turn off your conda environment
2. 有时，当你看到 msg_type doesn't have attribute, 你有可能一个field 给看漏了！
