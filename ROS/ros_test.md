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
