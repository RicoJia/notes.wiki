
##ROS Foundamentals---------------------------

### log messages
1. rosout is the console reporting mechanism. It is: a rosout node, /rosout topic, GUI tools, like rqt_console. 
    - rosout also uses `rosconsole` package which provides interface to roscpp, stream like or printf like.
        1. ROS_INFO("lol %s", "hello"); // printf style. 
    - all `rosconsole` APIs are like `ROS_`
    
2. 5 levels of base debug messages (all macros, transfers a stringstream into logging system, log4xx, stringstream and the log4xx is destroyed when this process is completed). 
    - ROS_DEBUG
    - ROS_INFO
    - ROS_WARN
    - ROS_ERROR
    - ROS_FATAL

No need for endl because it's already line-oriented (generate a single line). 

    **In launchfile, output = "screen" will not print debug. Therefore you need to have a .config**
    
3. Extensions
    - named ```ROS_DEBUG_NAMED("test_only", "Hello %s", "World");``` will print  os.<your_package_name>.test_only - good for printing the names out.     
    - conditional ```ROS_DEBUG_COND(x==0, "uh oh");```
    - once ```ROS_DEBUG_ONCE("this will print once")```
    - throttle ```ROS_DEBUG_THROTTLE(60, "this will print every 60 s.")```. At most once per second. 
    
4. polling vs interrupts
THROTTLE msgs uses polling to wait for a certain amount of time. Polling is like sleep() with higher resolution: the host constantly checks if the controller is ready for I/O. (when the controller is ready, the comunication will start, otherwise, it always checks)

Interrupts are: generate a short service routine, execute it, and return the control back. 
**In general, bad idea.**

5. DEBUG, INFO are sent to std_out, WARN, ERROR, FATAL are sent to std_err(both are streams, and you cand direct them to a file thru pipes.)
 
6. How to set logging? 
 - check the node name, and its node/set_logger_level service. **Every single node should have this, but sometimes your node does not have package/name as namespace. So, be careful here.**
 - in launchfile, do 
 ```    
 <node pkg="rosservice" type="rosservice" name="set_planner_interface_aw_log_level" args="call --wait /planner_interface_aw/set_logger_level 'ros.aw_navigation' 'fatal'" />
```



### ros timer Callbacks
- The purpose is to call a callback at a fixed rate. It is not for hard timing purposes. 
- ros::Time::now() returns 0 until the first /clock msg is received. So use a loop for that


### Publisher & Subscriber
1. simple publisher:
```cpp
    ros::Publsher vel_pub
    vel_pub = nh.advertise<geometry_msgs::Twist>("cmd_vel", 50);
    geometry_msgs::Twist twist_msg; 
    twist_msg.... = ;
    vel_pub.publish(twist_msg)
```
2. Dead sinks = topic with no publisher. Leaf topics: topic with no subscriber. debug: All topics used for debugging. 

3. Initialize your subscriber callback at the end, **or publishers might publish prematurely!!**

### Services
#### Command line Commands for Ros Services
1. double tab to auto complete rosservice call /service_name

#### Making Services
1. simple service client 
```cpp
    ros::ServiceClient set_pose_srv_client;
    set_pose_srv_client = nh.serviceClient<turtlesim::TeleportAbsolute>("/Odometer/set_pose");
    ros::service::waitForService("/Odometer/set_pose", 10);
    turtlesim::TeleportAbsolute srv;
    srv.request.theta = 0.0;
    srv.request.x =  wp_vec[0].x;
    srv.request.y =  wp_vec[0].y;
    if (set_pose_srv_client.call(srv)) {
    ROS_INFO("Odometer Pose has been reset successfully!");
} else {
    ROS_WARN("WARNING: Odometer Pose failed to be reset!");
}
```

- Note:  this also works with dynamic_reconfigure service calls, such as /set_parameters. You just need ```client_.call(req,res);```

2. create service server in C++   http://wiki.ros.org/ROS/Tutorials/CreatingMsgAndSrv
  1. create srv file in srv folder (这个会自动generate service.h)。 
  2. in package.xml, add   
    ```
        <exec_depend>message_runtime</exec_depend>
        <build_depend>message_generation</build_depend>
    ```
     in Other packages that use your pkg, you need: 
     ```
          <exec_depend>prm</exec_depend>
          <build_depend>prm</build_depend>
          
    ```
    - when I create the start srv, even though I'm not depending on any package's msg, it seems like I still need generate_messages{dependencies} in CMakelists.txt? 
        yes, this is needed for everything!

  4. in CMakeList, add
  ```
        find_package{
        catkin REQUIRED COMPONENTS
        message_generation
        std_msgs}       //if you use int32, etc in your srv.        
     add_dependencies(${PROJECT_NAME} ${${PROJECT_NAME}_EXPORTED_TARGETS} ${catkin_EXPORTED_TARGETS})
    d. add_service_files(
        FILES
        teb_inquiry.srv
)

    e. catkin_package(message_runtime)
    f. uncomment 
       generate_messages(
          DEPENDENCIES
          std_msgs
        )
  ```
    
    f. in your c++ file: you need: 
        ```cpp
         #include <pkg/srv_name.h>
           
        1. class lol{
           ros::ServiceServer service;}     // Public or private doesn't matter
        2. lol(){service = nh.advertiseService("set_pose", &Odometer::set_pose, this);}
                    //(nh2 makes this a private service, i.e, name space is /Node_name, so you need private node handle nh2)!
                    
        3. bool Odometer::set_pose(turtlesim::TeleportAbsolute::Request &req, turtlesim::TeleportAbsolute::Response &res){
                auto init_pose = Twist2D(req.theta, req.x, req.y);  //default pose
            diff_drive = DiffDrive(init_pose, wheel_base, wheel_radius);
            return true;        //has to return bool 
        }
        
        ** Actually if you don't need the response, you can omit the name of the response but keep the whole turtlesim::TeleportAbsolute::Response. 
        
        your service need to return a bool separately, so everytime you call the service, you know if the response is invalid. (FYI, when you write a service client
        you also need to return a bool)
        ```
3. ros::service::call
 - ROS's messaging system (Topics, Services) are developed on RPC-XML, where RPC (Remote Procedure Call ) enables different procedures in different processes to call each other. (so they have different address spaces, where processes on different machines have different physical processes, and on the same machine has different virtual addresses.). XML encodes this RPC. 

So you can use this to call any service, whether or not they're customly built. 
[See More details about Service, Topics, RPC](http://wiki.ros.org/ROS/Technical%20Overview) 
 - 
  
4. If you need an "universal service", that is, not depending on another package for building its srv file, then you might need to consider dynamic_reconfigure. 
    Method 1: global calls local 1, local 1 will call planner 1 - potential asynchronization issue
    Method 2: global calls planner 1, but this wouldn't work
    Method 3: lcoal planner calls global planner, upon getting a new plan. Global plan should have /get_params, then call the secondary planner param. Not the most straight-forward way but should work. (no service called get_params!!)
    Method 4: setting parameter server. global will change its private parameter: /move_base/GP/speed_limit -> fastrack base local planner.
    
       
5. Nuances
- **If there is no callback:** service call will be pushed to the server queue -> will have to wait forever for the server to respond, and block the client node from proceeding (blocking) -> it will return once the call is done (but that never happens in this case). 

- **When does a service call fail?** service fails when you didn't waitforservice, or have connection failure or return false (so the response will not be sent to the caller), not when connection succeeds and has to wait for ros::spin call..
If the service call succeeded, call() will return true and the value in srv.response will be valid. If the call did not succeed, call() will return false and the value in srv.response will be invalid.


### Messaging 
1. MessageEvent - Used to retrieve metadata, such as publisher node name, time of receipt. 
e.g, 
```cpp
void callback(const ros::MessageEvent<std_msgs::String const>& event)
{
  const std::string& publisher_name = event.getPublisherName();
  ros::Time receipt_time = event.getReceiptTime();
  const std_msgs::StringConstPtr& msg = event.getMessage();
}
```

2. echo
    - echo once: ```rostopic echo /topic -n1```
    
3. ptr, constptr ...
```cpp
void someCb(const std_msgs::String::ConstPtr& msg);     //ConstPtr, Ptr are generated by message_generation. They are typedefs for smart pointers. 
```
- Intraprocess message passing: If you launch publishes & subscribes to the same topic in the same node (like a nodelet manager), just this **boost::shared_ptr** is being passed, and no **serialization, deserialization** is involved. If in different nodes, copies are still made for serialization (deserialization: a message is received -> gets pushed onto queue -> gets deserialized for the first callback which requires copying. ). 
It's only mostly safe if the ptr is not modified after reception. 

http://wiki.ros.org/roscpp/Internals

4. Be careful with having custom messages with the same name built in different workspaces - they might be able to override one another!! 【坑】 

5. Great Tool: rosmsg show ... so you can see the current definition of a message. 

7. KEY TAKEAWAY: after you build a message, you should remove /build, /devel, and build it immediately!!
    
### Name space and Node handle
1. name space: usually given in launch file.
  - ros::NodeHandle nh("name") gives /name_space/name
  - ros::NodeHandle nh2(nh1, "nh2") gives /name_space/name/nh2. 
  - ros::NodeHandle global_nh("/global") gives /global, and cannot be given a namespace in launch file. 
  - ros::NodeHandle private_nh("~private") gives /node_name/private. 
  - ros::NodeHandle private_nh("~"); gives /node_name
2. remapping from command-line
```rosrun package node /name:=/some_name``` (so this will remap /name regardless of the namespace. Otherwise, node_name space will be applied.) 
    - changing the namespace of a node
    rosrun turtlesim turtle_teleop_key __ns:=ajsim
    - you can also do: __master:=
3. Assign a private parameter: 
rosrun rospy_tutorials talker _param:=1.0
4. when the node reads params, the param should have the private name space. Read below for ways to set that. 
5. In code, you can **Check the name of the node by:**
```    ROS_INFO("Name is %s", ros::this_node::getName());```
6. A ros plugin is not a node, so when you set name space, always do ```nh.NodeHandle private_nh("~" + plugin_name)```, so the plugin will have the intended namespace. 
check a node handle's namespace ```std::string ros::NodeHandle::resolveName(const std::string& name, bool remap = true); ```
E.g, 
```
ros::NodeHandle private_nh("~/" + name);
std::string planner_full_name = private_nh.resolveName(""); //will append the full nh handle here
```
7. <param> tag in launch file does not have the ns attribute. So to specify ns, you need ```name="namespace/name"```, but in <rosparam> there is. See wiki. 


## CMakeList.txt--------------------------- 
#### Work with Custom ROS Libraries
1. add a library
    ```
    catkin_package(LIBRARIES ${PROJECT_NAME})
    add_library(moo src/moo.cpp)
    target_link_libraries(foo moo)  -- This links foo against libmoo.so
    install(TARGETS ${PROJECT_NAME} DESTINATION ${CATKIN_PACKAGE_LIB_DESTINATION})
    ```
2. Use a library
    ```
    find_package(LIB_NAME)
    catkin_package()
    #add_dependencies(node ${rigid2d_EXPORTED_TARGETS}) # this is for using actions, services, etc. from another package. Your library should not contain any ROS libraries. 
    target_link_libraries(node LIB_NAME)
    ```
    In package.xml, 
    ```
    <depend>LIB_NAME</depend>       
    ```
    **Note: if your LIB_NAME is not a ros package, rosdep will have a hard time finding it!**
3. rosdep
    rosdep install --from-paths src --ignore-src -r -y
    
#### Build targets
1. If your target depends on another target, which needs messages, services to be built, include
``` add_dependencies(some_target ${catkin_EXPORTED_TARGETS})```, if your target uses messages generated by your own package, have this ```add_dependencies(some_target ${${PROJECT_NAME}_EXPORTED_TARGETS})``` 
Therefore, your best bet is ```**  add_dependencies(some_target ${${PROJECT_NAME}_EXPORTED_TARGETS} ${catkin_EXPORTED_TARGETS})**```

#### Use Eigen
    ```
    find_package (Eigen3 REQUIRED)
    catkin_package(DEPENDS Eigen3)
    ```
    in hpp
    ```
    #include <Eigen/Dense>
    ```
    
## Nodelets---------------------------
### Principle
**https://learning.oreilly.com/library/view/ros-programming-building/9781788627436/49c4064b-5987-45c4-acf3-52b8c5ee9191.xhtml**

When you have high volume of data to tranfer between nodes, you might spend a lot of time packaging & unpackaging the data (over TCP, involving copying and serialization). If you run the nodes on the same computer, you can simply pass the pointer to that data, so zero copy will be created. Of course, nodes on different computers won't be able to do it since your pointer won't make sense on other computers. 

Of course, you're reaching an agreement that your subscriber won't change the message thru the pointer. 

So nodelets ("threaded nodes") will be dynamically loaded into a nodelete manager, in the form of plugins (using pluginlib, cuz they are runtime libraries.). Then, the nodelet manager will have group these nodelets into a single node (single process), and every node will get a thread. Each threaded node, though, will get a separate namespace so they still appear to be different nodes.
So if two nodelets of the same nodelet_manager subscribe to/ publishes on the same topic, you use constptr to enable zero-copy intra-process communication. Otherwise, the message type will be the same.     
  
Currently, it is only available on **roscpp**.


### Further Caveats
https://www.clearpathrobotics.com/assets/guides/kinetic/ros/Nodelet%20Everything.html

### Layout
- nodelet_manager: node where a nodelet is dynamically loaded. It's listens to ros services, they can be embedded within running nodes. A nodelet will contact the nodelet manager to instantiate an instance of a nodelet.  

## TF & TF2 ---------------------------
###TF
#### Static TF
1. latched TF topics  /tf_static
    a. your fixed frame should be published here. to save bandwidth
    b. you should use latched topic (last message will be sent to any new subscriber) as in
    pub = rospy.Publisher('topic_name', std_msgs.msg.String, queue_size=10, latch = False). 
    c. on mobile robots, x is forward, y is left, z is up
    
2. static TF publisher 
Following (x y z qx qy qz qw frame_id child_frame_id  period_in_ms)
```
<launch>
<node pkg="tf" type="static_transform_publisher" name="link1_broadcaster" args="1 0 0 0 0 0 1 base_footprint odom 100" />
</launch>
```

#### Using TF
1. listen to TF
    ```rostopic echo tf```: that is slow!
    ```rosrun tf tf_echo parent_frame child_frame```
    

#### Debug transform TF
```
$rosrun tf view_frames
$ evince frames.pdf
```
or 
```rosrun rqt_tf_tree rqt_tf_tree```


#### Develop TF
1. **GOOD PRACTICE: USE TRY-EXCEPT**. Because tf will throw away frames if they come in too far apart. Try again on your next iterations. 
 - Use rospy.time() (most recent time?) instead of rospy.time.now() (the current time) 

2. **ROS MELODIC has tf2, but kinetic does not!!**

3. ros::Time::now() vs ros::Time(0) for TF - always use ros::Time(0) as it means "the latest". Every TF has a buffer, so when TF gets into 
a buffer from a broadcaster, it takes time.  

4. Example 
try{
    listener.waitForTransform(TARGET_FRAME, SOURCE_FRAME, ros::Time(0), ros::Duration(0.4));     //latest transform, to express SOURCE_FRAME IN TARGET FRAME, (T_target_source)e, with duration 0.4s. so this is Tsource-> target. 
    listener.lookupTransfrom(TARGET_FRAME, SOURCE_FRAME, ros::Time(0), transform);   
}

5. waitForTransform is blocking, until a valid transform comes in. 

#### Conversions
1. tf::StampedTransform -> tf::Transform, it is a child class, so you have all the Transform APIs. 
2. geometry_msgs::TransformStamped to tf::Transform 
    ```cpp
    static void tf::transformStampedMsgToTF 	( 	const geometry_msgs::TransformStamped &  	msg, StampedTransform & bt)
    
###TF2 
1. tf and tf2
 - tf is used on tf2, so tf2 is newer, but many concepts are the same
 - Most of tf is in tf2, except tf_conversions.transformations. tf2 uses external library transformations3d, which is NOT packaged in ROS> 
 - TF 2 can allow you to keep track of transforms for up to 10s, using a buffer
2. Documentation
 - tf2 Design Guide explains the rationale for tf2
 - tf2_ros Documentation provides a guide to the API The generated python API docs are broken.
 - If you download the source code (https://github.com/ros/geometry2) and look in the python files in the tf2_ros/src/tf2_ros directory, comments in the code describe the API
 - The python API parallels the C++ API so the C++ API docs are also useful
 - In particular, the python code for the tf2_ros is a useful resource.
 - It is also possible to generate the documentation locally using rosdoc_lite.
 - The transformations under tf_conversions.transformations are documented here.
 - It is also useful to read the source code to gain a better understanding of how it works.

#### Basics
1. create a listener
    ```cpp
    tf2_ros::Buffer tf_buffer;  
    tf2_ros::TransformListener tf_listener (tf_buffer); //make sure this tf_listener is persistent, like making it a member variable. 
    ```
2.look up a transform
    ```cpp
    world_to_robot_tf_ = tf_buffer.lookupTransform(TARGET_FRAME, SOURCE_FRAME, ros::Time(0)); //Don't we need to wait? 
    ```
3. tf2 conversions: 
    ```cpp
    tf2::doTransform (const geometry_msgs::PoseStamped &t_in, geometry_msgs::PoseStamped &t_out, const geometry_msgs::TransformStamped &transform)
    ```
    Note: doTransform can automatically check if t_in and t_out have the same frame_ids as transform. If t_in is already in the target frame, t_out will be copied. 
4. tf::Transform Inversion  ```tf::Transform::inverse()```

#### Comparison with geometry_msgs::Transform
- geometry_msgs::TransfromStamped
    - geometry_msgs::Transform
        geometry_msgs/Vector3 translation x,y,z
        geometry_msgs/Quaternion rotation, x,y,z,w
    - geometry_msgs::pose: 
        geometry_msgs/Point position x,y,z
        geometry_msgs/Quaternion orientation, x,y,z,w
- tf2::Transfrom                    //**#include <tf2/LinearMath/Transform.h>** If you cannot find the h file, go search the github!!
    - tf2::Vector3 getOrigin(),  
                  m_origin.x();
                  m_origin.y();
                  m_origin.z();
    - tf2::Matrix3x3 getBasis()     //**#include <tf2/LinearMath/Matrix3x3.h>**
                  tf2::Vector3() getRow(int i)
    - tf2::Quaternion getRotation() 
                  tf2::tf2Scalar getAngle()
                  tf2::Vector getAxis()
- conversions
    - geometry_msgs::Transform -> tf2::Transform
    ```cpp
    #include <tf2_geometry_msgs/tf2_geometry_msgs.h>
        geometry_msgs::Transform tf_g = tf2::toMsg(const tf2::Transform& T)
    ```
    
      
## Launch File ---------------------------
### tags
1. launch-prefix: can enable xterm, gdb, etc. **You can use an arg for simpler debug mode switch**
	- xterm: default terminal emulator for linux system running on X Window. You computer runs on GNOME and does not have xterm by default.
	once you hit xterm, it's going to give you X11 environment and a terminal window. 
	- it can be "" for nothing. 
	- anon: launch a node anonymously. It generates an anonymous id based on name.

2. passing args 
 - This is for basic types: str, bool, int, float
    ```
        <node pkg="rospy_tutorials" type="talker" name="talker">
         <!-- set a private parameter for the node -->
         <param name="talker_1_param" value="a value" />        
        <.node>
    ```
 - This is for more complicated types: in YAML
    ```
    <rosparam param="end_effector_initial_xyz">
        {"x":0.0, "y":0.0, "z":0.42}
    </rosparam>
    ```
    **In yaml, you can use the keyword pi**
 - 【tricky】a way to pass arguments in xacro: 
    ```
     <arg name="cmd" default="$(find xacro)/xacro --inorder $(find omnid)/urdf/delta_robot.urdf.xacro
       R_base:=0.18
       h_base:=0.009525
      "/>
    <param name="robot_description" command="$(arg cmd)"/> 
    ```

3. Substitute in an environment variable value
<arg name="something" default="$(optenv ENV_VARIABLE default_value)"/>
if ENV_VARIABLE is not set, then default_value will be used. 

4. \<param\> in included files will be travesed depth-first style. The last setting will win - the inner most setting will win. This is not recommended as the param name in a file might change. So use arg tag. 
    - \<param\> can have type inside. you can specify boolean. 
    - loading a yaml file to the current node namespace, under \<node\> tag <rosparam command="load" file="$(find turtle_control)/config/waypoints.yaml" />, in code use ros::NodeHandle (~)

5. all tags have \<if\>. Inside \<node\>, you cannot have a group tag, but can have \<if\>. 

6. rosparams
    - Once you set rosparam to something, it will be in the param server but you might need to start the program again so that it will take effect!
    - set parameter: on commandline rosparam set x 1 
        1. rosparam set does not take effect until rosservice call? Yes, needs to be loaded again.
        2. load Yaml the way above
        3. in launch file			
         ```
            <node name="waypoint_generator" pkg="turtle_control" type="waypoint" >
			    <param name="dist_thresh" value="0.1" />
			</node>
		```
	    4. load yaml from commandline, for a node     ```rosparam load src/nav_libraries/nuslam/config/params.yaml EKF_Odometer```EKF_Odometer 是你code 当中的ros::init的名字！！
	    5. in code ```nh.setParam("/global_param", 5);``` or ```ros::param::set("/global_param", 5);```
	    
    - get parameter: 
       1.  ```cpp
        ros::nodehandle("~" + name);    //or ros::nodehandle ("~nodename");  
        nh.getParam("x", x);  //Don't do frequency = nh2.getParam()!!! you will get a whole bunch of ones!! or nh.param("name", var_name, default_val); 
        ``` 
    **BE EXTREMELY CAREFUL WITH nh.param, if you don't put int default_val, var_name will be set to empty!!! got tripped here**
    - or barebone: which **Can be resolved in relative namespace.**
    ros::param::get("relative_name", relative_name)
       2. or *Python* 
     ```python 
     self.waypoints = use rospy.get_param("~name_of_variable")  #note, to check name, use rosparam list
     ```    
    
7. set groups if/unless args
 - 
 ```
 <arg name="robot" default='-1' doc =''\>
 <group if='$(eval arg('robot')!=-1)'>
 <group unless='$(eval arg('robot')!=-1)'>    
 ```
 it's equivalent to have, so eval needs to be followed by an argument 
 ```
 "$(eval arg('foo'))"
 "$(eval foo)"
 ```
8. remap a topic (naming)
```
   <node pkg="turtlesim" name="mimic" type="mimic">
    <remap from="input" to="turtlesim1/turtle1"/>	#change the node name of the topic to /turtlesim1/turtle1/topic_name
    <remap from="output" to="turtlesim2/turtle1"/>	# change the topic you publish. 
   </node>
``` 
### yaml

1. yaml cares about spacing. 
2. extra namespace can be added in the form of yaml dictionary: /rosparam_namespace/LOL
block style
```
LOL: 
    lol: "loll"
    lol2: "lolll"
```
is equivalent to flow style: ```LOL:{lol:"loll", lol2"lolll"}```

In yaml, there is no distinction bw private and public parameters. private parameters is just name resolution that adds extra name space to the variables. When you do ("~"), you are actually exapnding ~ into the current name space of your node.

3. The way to launch a vector of things, **You don't know the vector size!!**
``` yaml
plugins:
    - {name: obstacles, type: "costmap_2d::ObstacleLayer"}
```
``` cpp retrive list of list: 
00114   if (private_nh.hasParam("plugins"))
00115   {
00116     XmlRpc::XmlRpcValue my_list;
00117     private_nh.getParam("plugins", my_list);
00118     for (int32_t i = 0; i < my_list.size(); ++i)
00119     {
00120       std::string pname = static_cast<std::string>(my_list[i]["name"]);
00127     }
00128   } 
```

### Load parameters in Node handle
nh.hasParam("lol2"); 

### Loading rviz

2. loading view: 
    You need a .rviz file in your rviz directory. default view?   you can save rviz config file. if you have trouble loading urdf, maybe you have deprecated Joint_state_publisher! so close all your terminals.
    ```
    <node name="rviz" pkg="rviz" type="rviz" args="-d $(find prm)/config/visualize_prm.rviz" required="true"/>
    ```

## Action ---------------------------
1. You can publish a topic to invoke the action serverros_. 
    
## URDF ---------------------------
#### Simulate a Closed Chain Robot
1. URDF -> SDF(pybullet, sure thing); 
2. Moveit & URDF
    - URDF with floating platform
        1. In URDF, the platform is connected to the base by prismatic joints and this can be represented by joint states from PyBullet. 
        2. In Moveit ... we take in the goal pose, solve it with IK, but then visualization might be a problem...
        
3. You need an empty world link so Gazebo can load it
```  <link name="world"/>```

4. commonn trick for making a universal joint, or a spherical joint rpy in rviz, you make invisible dummy links: 
        <link name="knee_${id}" />

5. you can even specify if, else in ${PYTHON_CODE_HERE}
  origin xyz="${0 if axis == 'z' else h/2.0} 


## plugins ---------------------------
1. plugins can be launched in a node. see http://wiki.ros.org/costmap_2d#costmap_2d.2Flayered.Plugins. **Therefore, it is not a node. And you cannot find it in node list**

### Write simple plugin
0. Intro
   - Plugins are dynamically loadable classes ? that are loaded from a runtime library(shared object, dynamically linked library). To make a class a plugin, first, you need to inherit from the parent_class, then use use pluginlib in cpp and package.xml(pluginlib allows you to use class without source code.) to export this class, as a plugin that belongs to parent_class. Pluginlib will tell the build system about this plugin registration. Later, the plugin user can call "rospack" (tool to see live package info) to see which plugins are available under parent_class.  
   - then the plugin user can use pluginlib::class_loader to create an instance of the package. 
        
USEFUL RESOURCE：     
    1. http://wiki.ros.org/pluginlib/Tutorials/Writing%20and%20Using%20a%20Simple%20Plugin#CA-943e48873ca404b92210f6eace9312cb92727ae4_13
    2. Export: 
    http://wiki.ros.org/pluginlib
    
1. Basic structure: 
    C++ class (class funcs and registration) 2. Cmake, package.xml 3. extra xml file 4. Use plugin. 

2. class funcs: 
    a. Build a base class, and child classes
    b. you need default constructor; you also need initialize
   【重要】Registration: - Pay attention to the class qualifiers. 
    a. in .cpp file, need PLUGINLIB_EXPORT_CLASS(polygon_plugins::Triangle, polygon_base::RegularPolygon)    
   
3. Cmake     
    include_directories(include)
    add_library(polygon_plugins src/polygon_plugins.cpp)
    
  package.xml:  (only one <export>, registering the plugin in the ROS Package System)
       a.  <export>
              <pluginlib_tutorials_ plugin="${prefix}/polygon_plugins.xml" />
            </export>
        pluginlib_tutorials_ is the pacakage of the base_class lives. 
      
       【重要】b. Child class package.xml
         <build_depend>polygon_interface</build_depend>
         <run_depend>polygon_interface</run_depend> 
         
4. xml - to make it visible to ros tool chain
    a. should be with CMakelist.txt and package.xml
    b. library path: relative path to a library we want to export (in devel/lib)
    c. list all classes
    d. **Following naming conventions: base_local_planner is blp.xml, base_global_planner is bgp.xml!!**
    
5. Verification
    1. see plugin has been built to ros tool chain:  - output path to  polygon_plugins.xml
        rospack plugins --attrib=plugin pluginlib_tutorials_ 
        【技巧】Can be used to see all classes associated. 
    2. run the executable $./build/robot_arm_ik_plugin/polygon_loader
    
6. Use the plug-in
 - The ClassLoader must not go out scope while you are using the plugin. So, make class loader a member variable of that class. 
 - How to create an instance: 
  ```cpp
  performance_local_planner_loader_ = pluginlib::ClassLoader<nav_core::BaseLocalPlanner> ("nav_core", "nav_core::BaseLocalPlanner")
  performance_local_planner_ = performance_local_planner_loader_.createInstance(plp_name_);
  //this plp_name is the name in the xml file of the plugin. But the real name can be different.  
  ```
 - How to know the actual name of the plugin?    
  ```performance_local_planner_loader_.getName(plp_name_)```
5. Integrate with Moveit
https://answers.ros.org/question/293049/connecting-custom-ik-with-moveit/

### dynamic_reconfigure - make a service
0. package.xml:
```
  <depend>dynamic_reconfigure</depend>
```
1. cfg/ClassName.cfg
```
# Forearm camera configuration

PACKAGE='package_name'
import roslib; roslib.load_manifest(PACKAGE)
from dynamic_reconfigure.parameter_generator import *
gen = ParameterGenerator()
angles = gen.add_group("Angles")
#       Name                    Type      Reconfiguration level
#       Description
#       Default  Min  Max
angles.add("min_ang",           double_t, SensorLevels.RECONFIGURE_STOP,
           "The angle of the first range measurement. The unit depends on ~ang_radians.",
           -pi/2,-pi, pi)
gen.add("skip",                 int_t,    SensorLevels.RECONFIGURE_STOP,
        "The number of scans to skip between each measured scan",
         0, 0,  9)
gen.add("port",                 str_t,    SensorLevels.RECONFIGURE_CLOSE,
        "The serial port where the hokuyo device can be found",
        "/dev/ttyACM0")
gen.add("calibrate_time",       bool_t,   SensorLevels.RECONFIGURE_CLOSE,
        "Whether the node should calibrate the hokuyo's time offset",
         True)
exit(gen.generate(PACKAGE, "dynamic_reconfigure_node", "ClassName"))
```

**Then make it executable**chmod a+x your_package/cfg/ClassName.cfg

2. cpp file
```cpp
#include <dynamic_reconfigure/server.h>
#include <your_package/MyStuffConfig.h>

void callback(your_package::MyStuffConfig &config, uint32_t level)
{
           config.groups.angles.min_ang;
}

int main(int argc, char **argv)
{
  ros::init(argc, argv, "dynamic_reconfigure_node");
  dynamic_reconfigure::Server<your_package::MyStuffConfig> srv;
  dynamic_reconfigure::Server<your_package::MyStuffConfig>::CallbackType f;
  f = boost::bind(&callback, _1, _2);
  srv.setCallback(f);
  ROS_INFO("Starting to spin...");
  ros::spin();
  return 0;
}
```

3. CMakelist.xtx
```
 . find_package(catkin REQUIRED COMPONENTS dynamic_reconfigure ) 
 . generate_dynamic_reconfigure_options( cfg/MyStuff.cfg)  
 . include_directories(${dynamic_reconfigure_PACKAGE_PATH}/cmake/cfgbuild.cmake) 
 . add_executable(dynamic_reconfigure_node src/dynamic_reconfigure_node.cpp)
 . add_dependencies(dynamic_reconfigure_node ${PROJECT_NAME}_gencfg)
 . target_link_libraries(dynamic_reconfigure_node ${catkin_LIBRARIES})
```

### Dynamic_configureation, call an existing service 
1. service client cpp
```cpp
#include <dynamic_reconfigure/DoubleParameter.h>    // ROS already has it. 
#include <dynamic_reconfigure/Reconfigure.h>
#include <dynamic_reconfigure/Config.h> 

void ApproachMarker::EnableArTrackAlvar(bool enable) {
  dynamic_reconfigure::ReconfigureRequest srv_req;
  dynamic_reconfigure::ReconfigureResponse srv_resp;
  dynamic_reconfigure::BoolParameter enable_param;  //or dynamic_reconfigure::DoubleParameter double_param; 
  dynamic_reconfigure::Config conf;

  enable_param.name = "enabled";    //same for double_param
  enable_param.value = enable;
  conf.bools.push_back(enable_param);

  srv_req.config = conf;

  if (ros::service::call("/ar_track_alvar/set_parameters", srv_req, srv_resp)) {
    ROS_INFO("call to set ar_track_alvar parameters succeeded");
  } else {
    ROS_INFO("call to set ar_track_alvar parameters failed");
  }
2. Server: 
Do not forget to 

}
```

## Boost ---------------------------
### Boost Library
1. Several Boost library is already built into Linux (usr/local). So check the current version of boost, and if you need to sue a newer version of Boost, you should do find_package(Boost REQUIRED 1.65 COMPONENTS ..). This doesn't have to be built separately. (boost::shared_ptr does not even need to be included)

2. However, boost libraries need to be found, [here is how](http://wiki.ros.org/rosbuild/CMakeLists/Examples#Using_Boost) 
 
### Boost Shared_pointer
1. use case: when you have a small code, and there's ros::NodeHandle related object, you cannot define them right on the spot: because global variables are defined before main(), but your object depends on main. So, you use a ```boost::Shared_pointer```. 

```cpp
boost::shared_pointer<tf::TransformListener> tf_ptr;
int main(int argc, char** argv){
    ros::init(argc, argv, "my_handle"); 
    tf_ptr.reset(new tf::TransformListener); 
}
```

2. boost::shared_ptr vs std::shared_ptr
 - boost::shared_ptr is used more widely as it came about earlier than std::shared_ptr. 
 - Many message ptrs, such as std_msgs::StringPtr, are redefinitions of boost::shared_ptr: 
```cpp
typedef boost::shared_ptr< ::std_msgs::String> std_msgs::StringPtr
```
 - This is useful in intraprocess messaging, i.e, you have a subscriber and a publisher to the same topic in a single node. You publish the sharedptr, and the subscriber will get it. Ofc, you don't wanna change the sharedptr after it is received. 

If you wanna send different info, you need to create a new ptr. 
    - Nodelets are using this. 
    
3. ROS API has boost::shared_ptr<>, (as a default? ) but ROS2 has modern C++, with std::shared_ptr, not boost::shared_ptr. **As a result, you should also use boost::dynamic_cast**

4. boost::dynamic_ptr_cast

### boost::bind vs std::bind: boost::bind is more flexible than std::bind
 - Why do we need bind? 
 
```cpp
boost::bind(f, _1, 5)   //f(x, 5)
boost::bind(f, 5, _1)   //f(5,x)
std::bind1st(std::ptr_fun(f), 5)(x)    // f(5,x)
std::bind2nd(std:;ptr_fun(f),5)(x)      // f(x,5)
```

5. use this to pass in more arguments into a callback. 
```cpp
void callback(const geometry_msgs::Twist& msg, int lol){}; 
ros::Subscriber sub = nh.subcribe<geometry_msgs::Twist>("/cmd_vel", 1, boost::bind(callback, _1, 1000)); 
```    
or
```cpp
ros::Subscriber eef_sub = nh.subscribe<visualization_msgs::InteractiveMarkerUpdate>("/rviz_moveit_motion_planning_display/robot_interaction_interactive_marker_topic/update", 1, subCB);
void subCB(const visualization_msgs::InteractiveMarkerUpdate::ConstPtr& msg);
```

6. null ptr in boost: 
```shared_ptr<Foo> foo;  /* don't assign */ or return shared_ptr<Foo>(); ```

7. **WTF! in your current boost, you don't have boost::future (it is until boost3)**

## Multi-threading ---------------------------

 
### Nodelets
 allows to have nodes (3D point cloud, etc. ) to run multithreaded. 
 
### Simple example 
1. **Here I assume std::thread and std::scoped_lock will achieve the same thing as their boost equivalent**
```cpp
boost::mutex obj_mutex
boost::thread t1(obj.function);
boost::thread t2(obj.function);

obj_type::function{
    boost::mutex::scoped_lock(obj_mutex); 
}
```
[How to create a thread multiple ways](http://antonym.org/2009/05/threading-with-boost-part-i-creating-threads.html)

2. 
```cpp
    void FastrackBaseGlobalPlanner::makePlanSlowPlannerWrapper(boost::promise<bool> &p){
        p.set_value(true);
        ROS_ERROR("DELETE THIS: DONE SLOW PLANNING");
    }
    
    void another_func(){
        bool slow_planner_succ;
        boost::promise<bool> slow_planner_p;
        boost::unique_future<bool> slow_planner_f = slow_planner_p.get_future();
        boost::thread slow_planner_t{&FastrackBaseGlobalPlanner::makePlanSlowPlannerWrapper, this, std::ref(slow_planner_p)}; 
        slow_planner_succ = slow_planner_f.get();
    }
```
### Useful functions
    - Multi-threaded spinner
        ```
        ros::MultiThreadedSpinner s(4);   // Use 4 threads
        ros::spin(s);
        ```
    - asynchronous spinner
        ```cpp
          ros::AsyncSpinner s(4);  // Use 4 threads
          s.start();
          s.waitForShutDown(); 
        ```
    2. get thread ID
    boost::this_thread::get_id());

    
### Applications
#### In a complicated processing function
Even tho ROScpp subscribers are executed in single thread, if you have a large function where variables might change by subscribers, you want to lock the variables. So in this case, those subscriber callbacks will try to update the variable **After acquiring the same lock object**. If they cannot acquire the lock, they will be spinning.   

            
## Keyboard Interface ---------------------------
### How to use arrow key?  
1. use `key_teleop` node, which gives you linear and angular velocities. 


## Gazebo ---------------------------
### Command line
1. load a world: gazebo worlds/pioneer2dx.world

## Navigation Stack ---------------------------
### Services
1. Do not call costmap2d ros when initializing the global planner, because: 
```cpp
//move_base.cpp:  
plugin-initialization, move_base
planner_costmap_ros_ = new costmap_2d::Costmap2DROS("global_costmap", tf_);
planner_costmap_ros_->pause();
```
costmap will be initialized (including (dynamic reconfigure service)drsv and its callback), but paused. In the code, there is no spin. So the service caller will wait for spin forever, so this will hang. 


### Gazebo plugin


## ROS CPP guide ---------------------------
1. #ifndef: checks if something has been defined in the file, or in any included file. If not, define a variable: ```#ifndef #define #endif```
2. When you have output arguments: 
```cpp
int exampleMethod(FooThing input, BarThing* output);
```
use pointer instead of reference, because the reader has to read the funtion prototype to see if a variable can be modified.   
3. ROS Wrapper
A design patter that: instantiate an object (like costmap_2d), reads parameters from the parameter server, and subscribes to/ publishes on topics by namespace. 
For example costmap2d_ros:
``` cpp
Level 1 - a. YAML (dictionary form), launched under a node b. Node: other services, costmap_ = new costmap_2d::Costmap2DROS(COSTMAP_NAME, tf);

Level 2 - http://docs.ros.org/jade/api/costmap_2d/html/costmap__2d__ros_8h_source.html
Costmap2d_ROS (wrapper)
Costmap2DROS::Costmap2DROS(std::string name, tf::TransformListener& tf) //load parameters using XmlRpc list; 
**boost::shared_ptr<base_type> plugin_ptr = plugin_loader_.createInstance(type)   //use plugin
plugin -> initialize(); SUPER COMMON TO HAVE THIS PTR!!** 

Level 3 - http://docs.ros.org/jade/api/costmap_2d/html/classcostmap__2d_1_1Layer.html#a8238b7e03dc09bade9543a23addc65e2
BaseType(){some_base_variables; onInitialize} 

Level 4 - http://docs.ros.org/jade/api/costmap_2d/html/classcostmap__2d_1_1ObstacleLayer.html
ChildClass(){onInitialize(){...}}
``` 


## ROS Developer Guide ---------------------------
1. private_nh("~"+name); 
2. private_nh("var_name", local_var_name, default_value)    //Use default value
3. Be careful with the default compiler - it might be C++98! So you need to specify this. 


## Miscellaneous ---------------------------
1. in clion, if you do #include<>, it will not give you autocomplete (btw, the compiler will first search in pre-designated places for this)

2. for planner robot, 
    Quaternion q;
    q.w = cr * cp * cy + sr * sp * sy;
    q.x = sr * cp * cy - cr * sp * sy;
    q.y = cr * sp * cy + sr * cp * sy;
    q.z = cr * cp * sy - sr * sp * cy;       
theta = 2*atan(q.z, q.w); //z = sy, w = cy, where sy = sin(0.5yaw)
or
    tf2::Quaternion quat; 
    quat.setEulerZYX(yaw,pitch,roll)

## Common errors ---------------------------
1. Docker issues
  1. After catkin_make, docker does not give you the most updated version. 
    - source it again? Nope
    - Did you put the wrong debugging message in the wrong place?? Likely. 
  2. after rosdep, you run catkin build, but there's a long error message suggesting different alternatives, exit the docker and come back in.  
    
2. I see parameters when the ros node is not running? 
    - The built-in parameter server should not persist after ROS Master is shut down. This parameter is just a runtime dictionary. And has not been optimzed. But I can still see it? 

