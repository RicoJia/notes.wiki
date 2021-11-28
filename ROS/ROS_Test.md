========================================================================
## ROS unit testing
========================================================================

1. testing: you have three levels of testing:
    1. rosunit (unit test, same functionality as gtest)
    2. google gtest
    3. rostest (launch file that launches multiple nodes)
2. [gtest for ROS](https://personalrobotics.cs.washington.edu/software/unit-testing/)
    1. Basic procedure:
     - In test.cpp
     ```cpp
     TEST(TestSuite, testCase2)
     {
       const tf2::Stamped<Eigen::Vector3d> v(Eigen::Vector3d(1,2,3), ros::Time(5), "test");
       tf2::Stamped<Eigen::Vector3d> v1;
       geometry_msgs::PointStamped p1;
       tf2::convert(v, p1);
       tf2::convert(p1, v1);
       EXPECT_EQ(v, v1);
     }
     int main(int argc, char **argv){
      testing::InitGoogleTest(&argc, argv);
      return RUN_ALL_TESTS();
     }
     ```
     - In CMakelist.txt
     ```
     if(CATKIN_ENABLE_TESTING)
      catkin_add_gtest(tf2_eigen-test test/tf2_eigen-test.cpp)
      target_link_libraries(tf2_eigen-test ${catkin_LIBRARIES} ${GTEST_LIBRARIES})
     endif()
     ```
     - In package.xml
     ```
      <test_depend>rosunit</test_depend>
     ```
     - Run test with
       1. catkin_make
          - ```./bin/test/utest```
          - or ```catkin_make run_tests``, or
          - or ```catkin_make run_tests<TAB><TAB>``` to find the package to run.
       2. catkin build
        ```
        catkin build -v -i --make-args tests -- PKG_NAME
        catkin build -v -i --make-args test -- PKG_NAME
        catkin_test_results --verbose build  #(need this to view results)
        ```


    2. TestSuite is CamelCased
       testFunction is camelCased.

    3. std::cout should work!
    4. Test expressions
    Use ASSERT when we stop the test when a test fail. Use EXPECT so we can still get values out and continue the test.

     - add custom message
     ```ASSERT_EQ(ans.x, vec.x)<< "Talker add x's failed"<<.ans.x;```
     - string comparison ```EXPECT_STREQ(str1,str2);```
     - near ```EXPECT_NEAR(val1, val2, abs_error);```

    Internal Working: Print from rostest node: rostest is running on a randomly assigned port, and you don't know which port they're running.
       A: so after catkin_make run_all_tests, which compiles and launches the rostest. test, you can do $rostest test_file -r, then use rosconsole

========================================================================
## GDB
========================================================================
https://web.eecs.umich.edu/~sugih/pointers/gdbQS.html

Basic procedure: 

0. ```catkin_make -DCMAKE_BUILD_TYPE=Debug```     
    - if there's no extra compile mode, use this to debug. (in gdb, it should be g++ -g something.cc -o something)

1. ``` rosrun --prefix 'gdb --args' nuslam landmarks``` 

2. ```rosparam load dump.yaml``` namespace for loading the yaml file.  

3. if your hit run, the program will stop at where it crashes. 
    or hit ctrl+c, where it will stop somewhere. 
    
4. if you see some system function, turn on tui: tui enable, hit up

    - Debugging: GDB  https://u.osu.edu/cstutorials/2018/09/28/how-to-debug-c-program-using-gdb-in-6-simple-steps/
        1. compile your code, get a.out
        2. gdb
    
5. Keep Gazebo and Rviz running, and run the launch file separately. 

6. Use a launchfile. add launch-prefix="gdb --args" output="screen"


7. GDB commands
    1. bt: backtrace. 

    2. p is print
        a. print eigen vectors and values. print *X.data()@Length_X   where X is the eigen variable and Length_X is the product of its rows and columns

    3. you can do p mu.operator(something) you can run an operation. 

    4. n is next line, it will skip an entire function!!

    5. b linenum: sets break point. 
        in ros, do b namespace::class::function:linenum 

    6. info b: see breakpoints 
    7. delete breakpoint_num: delete a breakpoint  

    8. s is step 

    9. c is continue

    10. 牛逼: f is frame, which is the level of the function stack you're in. so you can go back to the previous frame and print the variables there!!!!

========================================================================
## Multi-threading 
========================================================================
### mutex
1. Basics
  ```
  std::mutex mtx; 
  mtx.lock()
  mtx.unlock(); 
  ```
2. recursive mutex
  ```
  void factorial (int i, int* result)
  {
      if(i == 0) return; 
      std::lock_guard<std::mutex> lk(m);  // acquire lock in an RAII object, which will be destructed regardless of exceptions.
      &result *= i;
      factorial(i-1, result);  
  }   //lockguard will automatically goes out of scope here. 
  ```  

### Lock 
- Motivation and Features: mutex is dangerous, not RAII. Think of **critical section as a room, mutexes are the "latches" for the locks on the door.** [Good Example](https://en.cppreference.com/w/cpp/thread/scoped_lock)
	- lock will be relinquished by mutex's destructor. 
	- **A good practice is to use smart_pointers on mutexes** 
	- ```#include <mutex>```

### Basic Locks
	- Lockguard 
		- lock_guard is an older version of scoped_lock (C++2017)
		- **Also works within a scoped block** 
		- you can have only one mutex for the lock_guard!
			```c++
				static std::mutex mtx; 
				{
					// Waiting to scquire the lock
					std::lock_guard<std::mutex> lg(mtx); 		
					// do stuff
				}
			```
	- scoped_lock
		- can put multiple mutexes in
			```c++
				// waiting to be able to put mutexes in
				std::scoped_lock lock(e1.m, e2.m);
				e1.do_stuff()
				e2.do_stuff()
			```
	- unique_lock: (TODO)
		- keeps track of ownership of a mutex? 
		- **It can unlock() while no one else can.** 
			```c++
			unique_lock::unlock()
			``` 
		- it can work on a "condition variable"
			```c++
				std::mutex mtx; 
				std::condition_variable condition; 
				void func1(){
					std::unique_lock<mutex> ul(mtx); 
					ul.unlock(); 
					condition.notify_one(); 
				}
				void func2(){
				std::unique_lock<mutex> ul(mu); 
				condition.wait(ul);		//waiting on the other lock
				lock.unlock(); 
				}
			```
		- it can defer locking 
			```c++
				std::unique_lock<mutex> ul1(mtx1, std::defer_lock); 
				std::unique_lock<mutex> ul2(mtx2, std::defer_lock); 
				//DO STUFF
				std::lock(ul1, ul2);	//locks atomically
			```
