========================================================================
## Common Utils
========================================================================
1. toSec: ```double secs =ros::Time::now().toSec();``` 

========================================================================
## URDF
========================================================================

========================================================================
## Xacro
========================================================================
### Basics
1. Xacro file:
    1. it's an xml file that **automates writing URDF file** (most robots use Xacro, not URDF directly). 
    2. **It can use simple math** (read using python and that library is already loaded.).
    3. It **has Xacro Macro (functions)**, which allows you to create instances instead of writing everything out in URDF (Create two identical arms) 
    4. Then, **it can be converted to URDF**, and **can be loaded onto robot_description in launch file**. This conversion is automatic.
    
2. [Example](https://github.com/m-elwin/me495_urdf.git)

========================================================================
## Rviz
========================================================================
### Basics
1. rviz by default will give you x,y,z view
2. joint_state_publisher:
    1. information flow: 
        ```
        message topics on the source list (different sensors), or robot_description from URDF file
        ->Joint state publisher (JSP) 
        -> joint_state topic (sensor_msgs/Jointstate).
        -> robot_state_publisher 
        -> /tf and /tf_static.
        ```
    2. ```sensor_msgs/Jointstate``` contains effort (force, torque), position, velocity 
    3. creates a bar, which is useful for debugging. TODO bar? 
        - In URDF, you set it to ```~use_gui = True```.
        - In rosrun command line, you go ```_use_gui:=true``` 
    4. default value publishes default value so your /tf is in valid state even though other parts of your system is not working

    5. Example, it looks like:
    ```yaml
    header: 
    seq: 808
    stamp: 
      secs: 1572732076
      nsecs: 113363027
    frame_id: ''
      name: [linear, rotational]
    position: [-5.204, -0.7898988]      #your joints. 
    velocity: []
    effort: []
    ```

3. ```robot_state_publisher```:  apply forward kinematics. 
    - **You gotta have: ** a launch file for 
        1. launching urdf in rviz, 
        2. robot_state_publisher
        3. joint_state_publisher.



### Markers
1. create markers that will automatically erase its previous position: 
    ```cpp
    visualization_msgs::Marker make_circular_marker(double x, double y, double circular_obstacle_radius, std::string frame_id,
                                                    unsigned int landmark_id){
        visualization_msgs::Marker marker;
        marker.header.frame_id = frame_id;
        marker.header.stamp = ros::Time();
        marker.ns = "Obstacles";
        marker.id = landmark_id;
        marker.type = visualization_msgs::Marker::CYLINDER;
        marker.action = visualization_msgs::Marker::ADD;
        marker.pose.position.x = x;
        marker.pose.position.y = y;
        marker.pose.position.z = 0.5;
        marker.pose.orientation.x = 0.0;
        marker.pose.orientation.y = 0.0;
        marker.pose.orientation.z = 0.0;
        marker.pose.orientation.w = 1.0;
        marker.scale.x = circular_obstacle_radius*2;
        marker.scale.y = circular_obstacle_radius*2;
        marker.scale.z = 1.0;
        marker.color.a = 1.0; // Don't forget to set the alpha!
        marker.color.r = 0.0;
        marker.color.g = 0.0;
        marker.color.b = 1.0;
        return marker;
    }
    ```

2. Draw Path using ```nav_msgs/path``` 
    ```cpp
    void RealWorld::draw_path(){
        //TODO
        geometry_msgs::PoseStamped pose;
        pose.header.stamp = ros::Time::now();
        pose.header.frame_id = map_frame_id;
        pose.pose.position.x = x;
        pose.pose.position.y = y;
        pose.pose.orientation = quat;
        path.header.stamp = ros::Time::now();
        path.header.frame_id = map_frame_id;       //TODO: right?
        path.poses.push_back(pose);
        path_pub.publish(path);
    }
    ```

3. marker: use line list to draw lines: [link](https://github.com/RicoJia/Robot_Arm_Simulations/blob/master/src/marker)

### Tips and Errors for Rviz
1. URDF-> /tf?
    1. add each link slowly. you can view it in
    ```bash
    roslaunch urdf_tutorial display.launch model:=<path/to/urdf> (if the first link is called "base_link")
    ```


========================================================================
## TF
========================================================================
### Concepts
1. transforms are assigned to each node in the transformation tree. 
    - Each transform has one parent node, but unlimited number of children. 
    - You can choose frame (coordinates you use to represent the system) arbitraily, but the right frame will reduce math required. 
    - **you need a base link**, and each link is a tree structure: child and parent

2. transform must have:
    ```
    frame_id: "body" (unique frame id)
    time stamp
    (see RVIZ section for example)
    ```
    - timestamp attached to the marker message is ```ros::Time()```, which is time Zero (0), so the marker always gets displayed. 
    - If you use ros::Time::now() or any other non-zero value, rviz will **only display the marker if that time is close enough to the current time**, 
        - "close enough" depends on TF. 

3. ```/tf``` topic
    1. any node can publish and retrieve info on /tf. 
    2. broadcaster: broadcasts from multiple node, and their frame_id is based on their names; 
    3. each message creates an edge??
    4. Do not broadcast something that conflicts
    5. Listerner:
        1. maintain 10s history of frames. you can query the transformation bw frame A at Xs and frame b at Ys. 
4. Conventions
    1. on camera, z is forward, x is right, y is down
    2. preference order of orientation: quaternion > rotation matrix SO(3) > fixed axis euler angle, XYZ > relative axis euler angle rotation: ZYX

4. origin: center of the body. child is translted by xyz, relative to the joint to parent link. 
    - roll, pitch, yall are rotated about fixed x, y, z

5. joints: its origin and position are relative to the LAST joint
    - revolute: you have joint limits.
    - continuous: no joint limits revolute joint
        - joint_state_publisher only publishes -3.14 to 3.14 for continuous joints!
    - fixed: transformation does not change b/w two links
    - floating: all 6 dof can move
    - planar: 2dof traslational, on a plane
    - a universal joint can be composed of two revolute joints, with dummy links (you still need geometric tags, but set the size to 0). 

4. example
    1. link no rpw, the center of the box is just elevated by 0.3m. Remember the box by default is "half burried" in all dimensions.
        ```xml
        <link name="right_leg">
          <visual>
            <geometry>
              <box size="0.6 0.1 0.2"/>
            </geometry>
            <origin rpy="0 0 0" xyz="0 0 0.3"/>
          </visual>
        </link>
        ```
    2. #additional information is <axis> tag. by default, it's x axis;
        ```xml
        #another additional thing is <limit lower="-10" upper="10" effort="100" velocity="100" /> for prismatic, revolute joints.
        <joint name="rotational" type="continuous">
          <origin xyz="1.5 0 0.5" rpy="0 0 0" />
          <parent link="body" />
          <child link="arm" />
          <axis xyz="0 0 1"/>
        </joint>
        ```



### Code
2. construct a tf
  ```cpp
    geometry_msgs::TransformStamped RealWorld::construct_tf(const rigid2d::Twist2D& pose_twist, const std::string& frame_id, const std::string& child_frame_id )
    {
        geometry_msgs::TransformStamped trans;
        tf::StampedTransform transform;
        current_time = ros::Time::now();
        trans.header.stamp = current_time;
        trans.header.frame_id = frame_id;
        trans.child_frame_id = child_frame_id;

        trans.transform.translation.x = pose_twist.x;
        trans.transform.translation.y = pose_twist.y;
        trans.transform.translation.z = 0.0;
        geometry_msgs::Quaternion quat = tf::createQuaternionMsgFromYaw(pose_twist.theta);
        trans.transform.rotation = quat;
        return trans;
    }
  ```

3. ```TransformBroadcaster``` 
    ```cpp
    tf::TransformBroadcaster world_actual_robot_broadcaster;
    world_actual_robot_broadcaster.sendTransform(world_actual_robot_trans);
    ```

### Quat, Euler Conversions
1. quaternion to euler:
    ```cpp
    tf::Quaternion q(
            odom_msg.pose.pose.orientation.x,
            odom_msg.pose.pose.orientation.y,
            odom_msg.pose.pose.orientation.z,
            odom_msg.pose.pose.orientation.w);
    tf::Matrix3x3 m(q);
    double roll, pitch, yaw;
    m.getRPY(roll, pitch, yaw);
    auto T_sb = Transform2D(Vector2D(x_sb, y_sb), yaw);
    ```

2. ```geometry_msgs::Quaternion``` to```tf::Quaternion``` 
    ```cpp
    #include <tf/transform_datatypes.h>
    quaternionMsgToTF(quat_msg , quat_tf); 
    ```

3. ```tf::Quaternion``` to ```geometry_msgs::Quaternion``` 
    ```cpp
    #include <tf/transform_datatypes.h>
    quaternionTFToMsg(quat_tf , quat_msg);
    ```

4. quaternion conversions bw geometry_msgs and tf2
    ```cpp
    #include <tf2_geometry_msgs/tf2_geometry_msgs.h>
    tf2::Quaternion quat_tf;
    geometry_msgs::Quaternion quat_msg = ...;

    tf2::convert(quat_msg , quat_tf);
    // or
    tf2::fromMsg(quat_msg, quat_tf);
    // or for the other conversion direction
    quat_msg = tf2::toMsg(quat_tf);
    ```

### Tips and Errors for TF
1. if you see a white blob, you may need **base_link**, [see here](https://answers.ros.org/question/207947/how-do-you-use-externally-defined-materials-in-a-urdfxacro-file/)

========================================================================
## Gazebo
========================================================================
1. nodes to run:
    - roscore & (background running)
    - rosrun gazebo_ros**gazebo** 
    - rosrun gazebo_ros**gzserver** 
    - rosrun gazebo_ros**gzclient** 
    - rosrun gazebo_ros**spawn_model** 
    - rosrun gazebo_ros**perf** 
    - rosrun gazebo_ros**debug** 

2. real time factor: simulation time vs real time

3. Create package, [see here](https://www.theconstructsim.com/ros-projects-exploring-ros-using-2-wheeled-robot-part-1/)

4. visualizing your sdf file. [link](https://www.youtube.com/watch?v=8OiH5nWHBb0)
    - try putting your .config and .world in a folder in ```~/.gazebo/models/my_bot_model``` TODO? why this directory?

5. make launch file for your world:
    1. make sure it started in pause!    
        ```xml
        <launch>
        <!-- We resume the logic in empty_world.launch, changing only the name of the world to be launched -->
       <include file="$(find gazebo_ros)/launch/empty_world.launch">
        <arg name="world_name" value="$(find ddrive)/world/ddrive.world"/> <!-- Note: the world_name is with respect to GAZEBO_RESOURCE_PATH environmental variable -->
        <arg name="paused" value="false"/>
        <arg name="use_sim_time" value="true"/>
        <arg name="gui" value="true"/>
        <arg name="recording" value="false"/>
        <arg name="debug" value="false"/>
        ```
        - If you pause gazebo, you pause ROS timer too 

    2. **Spawn your model Tricky**: when you save a world model, if your robot is already in the world model, it will become part of your model!!
        ```xml
        <node name="mybot_spawn" pkg="gazebo_ros" type="spawn_model" output="screen"
          args="-urdf -param robot_description -model diff_drive2 -x $(arg x) -y $(arg y) -z $(arg z)" />
        ```
6. Running gazebo
    1. always keep ```rosrun gazebo_ros gazebo``` running,**convenient** 
    2. spawn model
      ```bash
      rosrun gazebo_ros spawn_model -sdf myrobot.sdf       - run your sdf model
      rosrun gazebo_ros spawn_model -urdf myrobot.urdf     - run urdf first
      ```
    3. when you kill the spawn node, your model should be removed too. 

### sdf
1. you need **inertial and visual properties** for links to show in Gazebo!

2. URDF material tag doesnt get translated, so you need to include this separately. (?)

3. Good practice
    1. **gazebo tags: should be placed in .gazebo file**, 
        - TODO include this in URDF??
    2. **place xacro parameters in .yaml file, and include this in xacro** 
    3. write launch file for starting gazebo, with simulation **PAUSED**!!
    4. **Gazebo DOESN't like zero for sizes**, etc.

4. what are mu1, mu2?
    they are different directions, x and y.

5. **YOU HAVE TO SPECIFY COLORS** THE URDF's Color is not being read by Gazebo 


### Tips and Errors for Gazebo
1. How to make a robot following twist - build node that listens to cmd_vel, and outputs
    1. services: 
        - ```/gazebo/apply_joint_effort```
        - ```/gazebo/clear_joint_effort``` 
        - it's generic but very inefficient because of the service calls, and interface an actual robot has
    2. velocity is the body velocity of the base link
    3. **the velocity is the same** despite the frequency you post things. So Fake encoders should take that frequency into account

2. Debugging: if shit happens, try: 

    ```bash
    ps aux | grep gazebo   see all gazebo processes
    gazebo --verbose
    killall gzserver
    # or restart your computer
    rosnode kill - like rosnode list, but you can kill nodes here!
    ps aux | grep ros     - see all ros processes
    ```
    1. trick: **have gazebo running instead of starting it in the launch file** make it easy to spawn and remove your model. 


