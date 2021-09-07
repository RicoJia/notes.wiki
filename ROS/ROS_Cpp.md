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

