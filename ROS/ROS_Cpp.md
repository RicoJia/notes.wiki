========================================================================
## Node
========================================================================
1. ros::Nodehandle n: the first nodehandle will fully initialize the node, last nodehandle will destruct the node. 

========================================================================
## MultiThreading 
========================================================================
### Basic Concepts
1. What do ros::spin() and ros::spinOnce() do? 
    - Messages will come to a buffer first and wait to be processed by these two functions.  ```ros::spin()``` will enter a loop, wait and execute callbacks. **So messages are processed on ONE thread**
    - You can do timer callbacks+ ros::spinOnce at the same time. 
    - ros has a single-threaded model, but behind the scenes it might use multiple threads to do network management, scheduling etc. ```ros::spinOnce``` will read all available callbacks on the queue. 


2. For callbacks on Multithreads
    - ```ros::MultiThreadedSpinner``` is a blocking spinner (so blocks a callback from being run on multiple threads)? 
    - start right away
    - ```ros::MultiThreadedSpinner(num_thread)```, num_thread = 0 will use 1 thread from all cores
    - Of course, if callbacks have shared data, there might be a race condition.
3. ```ros::AsyncSpinner``` is like ```ros::MultiThreadedSpinner``` with start(), so it can be started later. It's basically a thread pool servicing callbacks
    ```cpp
    ros::AsyncSpinner spinner(4); // Use 4 threads
    spinner.start();
    ros::waitForShutdown();
    ```

### Advanced Concurrency
4. To truly do "concurrent subscriptions", do 
    ```cpp
    ros::SubscribeOptions ops;
    ops.template init<std_msgs::String>("chatter", 1000, chatterCallback);
    ops.transport_hints = ros::TransportHints();
    ops.allow_concurrent_callbacks = true;
    ros::Subscriber sub = nh.subscribe(ops);   
    ```

========================================================================
## ROS Plugins 
========================================================================
1. ROS plugin is not a node, but instead a dynamic class that is **launched into a node**. [READ THIS FIRST](http://wiki.ros.org/pluginlib/Tutorials/Writing%20and%20Using%20a%20Simple%20Plugin)
    ```cpp
    ros::NodeHandle nh("~"+name);   //so this will get the intended namespace
    std::string full_name = nh.resolveName("")  // will prepend the full node name here. 
    ```
    - ```ros::NodeHandle::resolveName(NAME, remap=true);``` 

2. Principle:
    1. Shared Object, Dynamically Linked Lib
        - package.xml register it. 
        - Pluginlib is a dir of header files that's copied to public space, which defines ```The parent class```

3. Code
    1. cpp parent class ```polygon_base.h```
        ```cpp
        namespace polygon_base{
        class RegularPolygon
        {
          public:
            virtual void initialize(double side_length) = 0;    // Use this since ctor is not available
            virtual double area() = 0;
            virtual ~RegularPolygon(){}
          protected:
            RegularPolygon(){}  // required by pluginlib
        };
      };
      };
        ```
    2. CPP child class (you can have multiple): ```polygon_child.h```
        ```cpp
        #include <pluginlib_tutorials_/polygon_base.h>
        namespace polygon_base{
        class Triangle : public polygon_base::RegularPolygon
        {
          public:
            Triangle(){}
            void initialize(double side_length)
            {
              side_length_ = side_length;
            }
            double area()
            {
              return 0.5 * side_length_ * getHeight();
            }
          private:
            double side_length_;
        };
        };
        ```
    3. Export classes: ```src.cpp```
        ```
        #include <pluginlib/class_list_macros.h>
        #include <pluginlib_tutorials_/polygon_base.h>
        #include <pluginlib_tutorials_/polygon_plugins.h>

        // Full namespace is necessary
        PLUGINLIB_EXPORT_CLASS(polygon_plugins::Triangle, polygon_base::RegularPolygon)
        ```
    4. In class ```CMakelist.txt```, you can compile this now, so**we have a lib (not known for loading yet)** 
        ```
        include_directories(include)
        add_library(polygon_plugins src/polygon_plugins.cpp)
        ```
    5. Make plugin visible to **catkin toolchain**, ```(polygon_plugins.xml)``` 
        ```xml
        <library path="lib/libpolygon_plugins"> 
        # path to devel/lib/libpolygon_plugins.so
          <class type="polygon_plugins::Triangle" base_class_type="polygon_base::RegularPolygon">
          </class>
        </library>
        ```
    6. Export plugin 
        ```python
        <export>
          <pluginlib_tutorials_ plugin="${prefix}/polygon_plugins.xml" />
          #${prefix} defines path to the current pkg
          #pluginlib_tutorials_ is the name of the package base class lives in
        </export>
        ```
        - Verify you can see the plugin: ```rospack plugins --attrib=plugin ParentClass```: gives full path to the ```polygon_plugins.xml```. 
        - tool chain has ```"ros/package.h"```
            ```cpp
            ros::package::getPlugins(package, attrib_name, paths, force_recrawl);
            ```

    7. Use a plugin cpp        
        ```cpp
        #include <pluginlib/class_loader.h>
        #include <pluginlib_tutorials_/polygon_base.h>

        int main(int argc, char** argv)
        {
          pluginlib::ClassLoader<polygon_base::RegularPolygon> poly_loader("pluginlib_tutorials_", "polygon_base::RegularPolygon");
          try
          {
            boost::shared_ptr<polygon_base::RegularPolygon> triangle = poly_loader.createInstance("polygon_plugins::Triangle");
            triangle->initialize(10.0);

            boost::shared_ptr<polygon_base::RegularPolygon> square = poly_loader.createInstance("polygon_plugins::Square");
            square->initialize(10.0);  }
          catch(pluginlib::PluginlibException& ex)
          {
            ROS_ERROR("The plugin failed to load for some reason. Error: %s", ex.what());
          }
        ```
    8. Use a plugin, ```CMakelist.txt```
        ```cpp
        add_executable(polygon_loader src/polygon_loader.cpp)
        target_link_libraries(polygon_loader ${catkin_LIBRARIES})
        ```
4. rviz plugins
    - if parent class is ```rviz::Display```, then you will see it under display Add. If parent class ```rviz::Tools```, click +

========================================================================
### Nodelets
========================================================================
1. Principle: [Tutorial](https://learning.oreilly.com/library/view/ros-programming-building/9781788627436/49c4064b-5987-45c4-acf3-52b8c5ee9191.xhtml)

2. Motivation: High volume of data transfer between nodes: e.g., TCP's serialization & copying, has a lot of packaging & unpackaging.
    1. On same computer, you can pass a pointer. **Assuming message is not changed!**
    2. Nodelets do the above. They're "threaded nodes" that
        - Are **DYNAMICALLY loaded** (so they're plugins) into **nodelet manager**, then grouped into a single process
        - If two nodelets communicate over the same topic, you can pass the address around. Otherwise, the message type will be the same?
        - Appear to be independent, because their namespaces are preserved.
    3. Only available at roscpp

3. Caveats:
https://www.clearpathrobotics.com/assets/guides/kinetic/ros/Nodelet%20Everything.html

