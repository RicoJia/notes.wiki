## Concurrency
1. Motivation: Greatest thing of C++ is concurrency in STL, which provides a standardized behavior
2. There's hardware & software threads: 
  - hardware threads: usually more than one per core. 
  - Software threads: operating system manages this. 
    - Possible to have more software threads than hardware threads
    - schedulers will schedule. When one thread is blocked, another unblocked thread will be executed. 
    - ```std::thread``` is Cpp API for accessing lower level software threads (pthreads, Windows' threads)
3. Terms
  - Asynchronous means: you can do something else while waiting. Synchronous means: you have to wait there while something is being executed. 
### threads and join
- Basics: create a thread, put a callable in there -> the thread is "joinable" -> join the thread if you want to wait for it to finish, or detach it if you want it to run in the background
- std::thread 
	- by default there's a main thread.
	- basics
		```c++
		#include <thread>
		// thread will execute the callback in another thread. 
		std::thread th(callback); 
		//main thread keeps on going and waits here for the child thread to finish. at join. 
		th.join(); 
		```
	- ways to create thread
    ```cpp
		// 1. funcor
		class Functor{public: operator(){}}; 
		std::thread th1((Functor()));	//pay attention to the () here
		// 2. function
		void func1(){}
		std::thread th2(func2); obj
		std::thread(&Class::func, &Obj) // Note: needs pointer, **not smart pointer**
		// lambda expression
		std:;thread obj([]{cout<<"haha"; });
    ```
  - Create a thread, running another member object's function:  
    ```cpp
    class UtilWebserverTests : public testing::Test {
      private:
      util::Webserver ws_ = {"test_ip", 10086, {"about", "all"},
                 std::bind(&UtilWebserverTests::basic_webserver_callback, this, std::placeholders::_1)};
      std::thread ws_th_; 

      public:
      void SetUp() override {
        ws_th_ = std::thread (&util::Webserver::start, &(ws_));
      }
    }; 
    ```
  - You can get thread id as well
    ```cpp
    //std::thread::get_id() returns std::thread::id object, which can be compared. 
    th1.get_id() != th2.get_id(); 

    //id of the current thread
    std::this_thread::get_id()
    ```
- join() 
	- another thread can call ```th1.join()``` to wait for th1 to finish. 
	```cpp
	std::thread th1(func); 
  std::thread th2 = std::move(th1); 
  std::thread th3; 
  std::thread th4(func); 
	th1.join();		// bad: here no thread is associated with the thread object, so join() again will cause the program to terminate. 
	th2.join();     // this is joinable
  th3.join();   // not joinable


  // You haven't join th4 yet. If you want to destroy an obj, it has to be joinable!!
	```
  - Check joinability
    ```cpp
    //good: check if the thread is joinable; 
    if (th1.joinable()) th1.join()
    ```
    - If you don't call thread.join() on an obj, thread's destructor will be called at return. And **An error for std::terminate will be called**

- detach()
	- Daemon/Background threads: these thread objects are no longer associated with their objects. 
		```cpp
		if (th.joinable()) //same thing with the daemon thread. 
			th.detach(); 
		```
  - **Be very careful with detach: child function may live longer than the main function** 
    ```cpp
    #include <iostream>
    #include <string>
    #include <thread>

    void func(){
      std::string s{"C++11"};
      std::thread t([&s]{ std::cout << s << std::endl;});   // undefined behavior
      t.detach();
    }

    int main(){
      func();
    }
    ```
  - One app is logger, or you sure something will be done very fast. 

- **Caution** 
  - pass in argument by reference:
    ```cpp
    func(int& v);
    int v = 1;
    std::thread t1(func, std::ref(v));
    ```
  - ```std::thread``` might have no functions to execute
    - So it's an null handle
    - Could be: 
      - default-constructed
      - Moved thread
      - joined threads
      - detached threads
  - **Cannot copy std::thread** 
  - **Be careful with exceptions, conditions that keep the thread still joinable**
    ```cpp
    int main(){
      std::thread t1([]{
          do_work(); 
        });
        if (Some_Condition) t.join();   // if false, t will still be joinable, that will lead to std::terminate
      }
    ```
    - Reasons why STL does not implicitly make t join(), or detach()
      - we can't join() the thread unconditionally, because the thread may be in an infinitely that never completes
    - Solution to not joining a thread at the end of the current function scope: **RAII**
      ```cpp
      class RAII_THREAD{
        public:
          RAII_THREAD(int dummy_param, std::thread&& th)th_(std::move(th)){}      // Notice that dummy_param comes before th. That's because th might start immediately after they're initialized, and it is dependent on other params!! We want to make sure the other params are already there. 
          ~RAII_THREAD(){if(th.joinable()) th_.join(); }      
          std::thread& get(){return th_;}     //analogous to smart pointer

          RAII_THREAD(RAII_THREAD&&) = default;     // rvlaue ref, yes go have it. copy ctor and assignment don't make sense. 
          RAII_THREAD& operator=(RAII_THREAD&&) = default; 

        private:
          std::thread th_; 
      };
      ```
      - through get, two other threads might be able to get access to thread and do join(), which might be a race
      - Simultaneous calls are usually safe **only with const member functions**
      - **The key is to make sure we join the thread when function goes out of scope**
  - There's no interruptible thread. I.e, you can't interact with it. 
  - Suspend a thread only once: 
    - Use ```std::promise and std::future```
    ```cpp
    std::promise<void> p; 
    void react(); 
    void detect(){
       std::thread t1(
      []{
        p.get_future().wait();    //by default, this is std::future, not std::shared_future
        react(); 
      }); 
      ...     // Here you may get an exceptions
      p.set_value(); 
    }
    ```
      - Cons: in ..., p might not be able to set value if there's an exception. Then, t1 will hang
    - Better:  using RAII, so t1 will be automatically joined
    ```cpp
    void detect(){
      ThreadRAII tr(
      []{
        p.get_future().wait();    //by default, this is std::future, not std::shared_future
        react(); 
      }); 
      ...     // Here you may get an exceptions
      p.set_value(); 
    }
    ```
    - For cons, use shared future, whose **shared_state is known by all shared_future, like a better version of notify_all** 
    ```cpp
    std::promise<void> p; 
    void react(); 
    void detect(){
       std::shared_future<void> fu = p.get_future(); 
       std::thread t1(
        [fu]{
        fu.wait(); 
        react(); 
      }); 
      std::thread t2(   // another thread
        [fu]{
        fu.wait();
        react();
      });
    }
    ...     // Here you may get an exceptions, but fu will be destroyed, and other threads can read it!
    p.set_value(); 
    ```

- Condition Variable
  - Say you have two functions, that one function depends on another
    - You need an mtx, one lock guard, **at least one unique_lock**, and one condition variable
      - unique_lock so condition_variable can do ul.unlock(); 
      - You check the condition because of **spurious wakeups**, not just C++ has this problem!
    - Notify_one or notify_all: 
      - notify_all will wake up all threads, then they will fight for the lock. Contention!
    - Basic Eg (not recommended for the above reasons)
    ```cpp
    #include <mutex>
    #include <condition_variable>
    #include <thread>
    std::condition_variable cv; 
    std::mutex mtx; 
    int balance = 0; 
    void Foo(){
      std::lock_guard<std::mutex> lg(mtx); 
      balance += 30; 
      cv.notify_one(); 
    }
    
    void Bar(){
      // have a lock 
      std::unique_lock<std::mutex> ul(mtx); 
      // unlock, sleep, wakes up by cv.notify_one(), locks, evaluate predicate
      cv.wait(ul, [](){return balance > 60; }); //lambda has access to global variable;  
      // because Foo is executed once, cv will always sleep
    }
    
    int main(){
      std::thread t1(Bar); 
      std::thread t2(Foo);
      t1.join(); 
      t2.join(); 
    }
    ```
    - Draw backs: 
      1. you need a mutex
      2. there're spurious wakeups
      3. the Foo might finish before cv.wait even gets executed.
  - Solution to the drawbacks of pure cond var
    1. std::atomic is better than the one before
      ```cpp
      std::atomic<bool> flag = false; 
      void Foo(){
          ...
          flag = true; 
      }
      void Bar(){
          while (!flag);    // Polling    
      }
      ```
      - Drawback: your polling will ACTUALLY occupy a hardware thread. In condition variable, a blocking thread can be shut off and put to sleep. 
    2. A "mestizo solution"
      ```cpp
      std::condition_variable cv; 
      std::mutex mtx; 
      bool flag(false);     // you just need a bool
      void Foo(){
          ... 
          lock_guard<mutex> lg(mtx); 
          flag = true; 
          cv.notify_one(); 
        }
      void Bar(){
          ...
          std::unique_lock<mutex> ul(mtx); 
          cv.wait(ul, []{return flag;}); 
        }
      ```
      - no polling! 
      - Drawback: you set a bool, but also do notifying! Not clean up
    3. ```std::promise & std::future```
      ```cpp
     std::promise<void> p;
     void Foo(){
        ...
        p.set_value(); 
     }

     void Bar(){
        p.get_future().wait();    //?
        ...
     }

      int main(){
        std::thread t1(Foo); 
        std::thread t2(Bar); 
        t1.join(); 
        t2.join(); 
      }
      ```
      - Pros: 
        - No spurious wakeups, only condition_variables have it. 
        - Bar always knows when Foo finishes, even if Foo finishes before Bar starts! (not like condition_variable)
        - No mutex needed. 
        - No polling!
        - Just one variable for the "notification", very clean!
      - Cons: 
        - promise can be used only once, so this is for one-shot applications. 

- future::wait(): blocks until result becomes available
  - ```valid() == true``` (shared_state)
- std::thread::native_handle
  - returns the handle to the thread, defined by the compiler, working with pthread functions. 
  - access to POSIX threads (pthreads)
    ```cpp
    pthread_getschedparam(t1.native_handle(), &policy, &sch);
    ```

## Std::future, Std::Promise makes a "task"
- Data Channel: two end points, pass in ```std::promise``` and read from ```std::future```
  - **Each promise has one associated future**
    - A promise is meant to be used only once. 
      - So we cannot pass the same promise into multiple functions? - That's correct
    - each promise has a reference to a shared state, and result. The shared state can be: 
      - make_ready: the result has been stored in result, or exception has been stored in shared state. Then, unblocks thread that's waiting on the future. 
      - release: the promise gives up reference to the shared state. The reference might be destroyed, if this was the last reference. 
      - Abandon: promise stores and error code as exception. The state will be first make_ready, then release
      - Where is the shared state stored? 
        - In a place shared by ```std::promise```, last instance of ```std::shared_future```
        - Sometimes it's implemented on heap
    - Destructor of futures: **QUESTION: is it because If we don't call .get()???? TODO** 
      - if it's the last future for a shared state, non-deferred task, launched via ```std::async```, 
      **dtor will block until the task finishes**
      - In all other futures (e.g, don't have shared state, or deferred task, or launched by std::packaged_tasks)
        - dtor is basically calling "detach". 
        - decrementing the reference count 
    - so future that's 1. moved, 2. shared_future 3. copied shared_future might point to the same shared state. 
    - **therefore, we basically don't know if the dtor will block, because it depends on other threads.**
  - std::promise sets a value / **exception**. 
  - std::future gets value from std::promise, if the value is not ready, it will wait. 
    - aim to replace condition variables
  - So this is a setter-getter model
- basic example E.g
  ```cpp
  #include <iostream>
  using namespace std; 
  #include <future>
  #include <utility>
  using ull = unsigned long long; 

  void Foo(std::promise<ull>&& sumPromise){
    ull sum; 
    for(ull s = 0; s <10000; ++s){
      sum+=s; 
    }
    sumPromise.set_value(sum); 
  }

  int main(){
  std::promise<ull> sumPromise; 
  std::future<ull> sumFuture = sumPromise.get_future(); //(set up the setter-getter data channel)

  // Process promise on a different thread
  // we don't need sumPromise any more once we set up the data channel
  std::thread t1 (Foo, std::move(sumPromise)); 
  // You can do other stuff while waiting for Foo to finish. 
  sumFuture.get(); // get the value from future in 
  
  t1.join(); 
  }
  ```
- Use std::shared_future (two ways to get it, 1. from std::future::share() 2. type casting )
  - basic E.g
    ```cpp
    #include <iostream>
    using namespace std; 
    #include <future>
    #include <utility>
    #include <thread>

    using ull = unsigned long long; 

    void Foo(std::promise<ull>&& sumPromise){
      ull sum; 
      for(ull s = 0; s <1000; ++s){
        sum+=s; 
      }
      sumPromise.set_value(sum); 
    }

    void request(std::shared_future<ull>  sf){    //Note we're creating a copy, not reference
        cout<<sf.get()<<endl; 
    }

    int main(){
    std::promise<ull> sumPromise; 
    std::shared_future<ull> sf1 = sumPromise.get_future(); // There could be only one future

    std::thread tp(Foo, std::move(sumPromise)); 
    std::thread t1(request, sf1);
    std::thread t2(request, sf1);

    tp.join(); 
    t1.join(); 
    t2.join(); 
    }
    ```
- **If promise is destroyed before setting a value, future will throw exception**

- Multiple ways to get std::future
  - you can get only one std::future/std::shared_future from std::promise 
    ```cpp
    std::promise<ull> sumPromise; 
    std::future<ull> sumFuture = sumPromise.get_future(); //(set up the setter-getter data channel)
    std::shared_future<ull> sf3 = sumPromise.get_future();    //Illegal
    std::shared_future<ull> sf1 = sumFuture.share(); 
    std::shared_future<ull> sf2 = sumFuture.share();    //Illegal
    ```
  - std::future can be created using async
    ```cpp
    auto fut=std::async([]{return 3+4;});     // async is a promise
    std::cout << fut.get() << std::endl;
    ```
- Cautions of ```std::future```
- std::shared_future: not working with void Foo(const auto sf)??

### Std::packaged_tasks(C++11)
- Basic Usage: you create a future, then designate it to another thread
  - **you must start it on a thread**
  - **movable, not copyable, just like promise**
  ```cpp
  #include <iostream>
  #include <future>
  int addNumbers(int a, int b) {
    return a + b;
  }
  int main() {
    std::packaged_task<int(int, int)> pt(addNumbers);
    std::future<int> fut = pt.get_future();
    std::thread t(std::move(pt), 1, 2);     //You have to launch it. 
    t.join();
    std::cout << "The result is: " << fut.get() << "\n";
  }
  ```
- Usage: have a queue, and let another thread process these tasks
  - can be created with std::bind, lambda, or use ```std::thread(pt, 1, 2)```
  ```cpp
  #include <future>
  #include <iostream>
  #include <deque>
  #include <functional>
  #include <utility>
  int addNumbers(int a, int b) {
    return a + b;
  }
  std::deque<std::packaged_task<int()>> dq; 
  void print_num(){
    while (dq.size() > 0){
      std::packaged_task<int()> task = std::move(dq.at(0)); 
      dq.pop_front(); 
      task();     //it doesn't return int here, it's just executing. You need future to get the return value
    }
  }
  int main() {
    // std::packaged_task<int()> pt ([](){return 1+1; });
    // std::packaged_task<int()> pt = std::bind(addNumbers, 1,2);  //doesn't work, why?
    // std::threadi t1(pt, 1, 2); 
    std::packaged_task<int()> pt(std::bind(addNumbers, 1,2)); 
    dq.push_back(std::move(pt)); 
    std::future<int> fu = dq.front().get_future(); 
    std::thread t1 (print_num); 
    t1.join(); 
    std::cout<<"sum: "<<fu.get()<<std::endl;  
  }

  ```
### Std::async
- See above for basic usage of ```std::async```
  - std::async takes in lambda, functor, and std::function/function
  - std::async by default will randomly start running the function immediately / defer its start. 
    - You're truly starting a thread
    - You have control over it. 
    ```cpp
    int main(){
      auto asyncLazy=std::async(std::launch::deferred,[]{ return  std::chrono::system_clock::now();});
      auto asyncEager=std::async( std::launch::async,[]{ return  std::chrono::system_clock::now();});
      std::this_thread::sleep_for(std::chrono::seconds(1));

      auto lazyStart= asyncLazy.get();      // start when you call .get(), or wait() 
      auto eagerStart= asyncEager.get();    // already done
    }
    ```
      - ```std::launch::deferred``` and ```std::launch::async``` are in the enum ```launch```

- Wait (TODO)
  - wait_for
  - wait_until

- **Advantages of async**
  1. you can return an exception from ```std::async```
    - So you can do try catch
    - ```std::thread``` cannot handle exceptions from the function. you will get ```std::terminate```
    - If you create too many ```std::threads```, you'll get ```std::system_error```, even tho the function is **noexcept**
  2. No Over-subscription
    - when there're more software threads than hardware threads, the scheduler creates "time-slice" for each thread
      - When one time-slice is finished, a "context switch" is performed. 
      - If you switch from one hardware thread to another hardware thread for a software thread, 
        - CPU caches for that software thread contains little data & instructions. 
        - Pollutes CPU caches for other threads. 
    - ```std::async``` used cutting-edge scheduler. 
  3. Less load-balancing issue? 
    - Default is no guarantee for ```std::launch::async```, because that's running on a different thread immediately
    - So we're letting the scheduler to defer some executions. 
- Cons of Async
  1. Does not work well with TLS (thread local storage)
    ```cpp
    #include <future>
    thread_local int i = 0; 
    int f(){return ++i;}
    int main(){
      i = 1; 
      auto fut = std::async(f); 
      int new_i = fut.get();  // you may get 1 as you create an independent thread, or 2 from main()'s i
    }
    ```
  2. The default async mode cannot: 
    - Predict whether f is concurrently
    - f runs at all. 
  3. If we the launch policy is ```std::launch::deferred```, or we have the default launch that chooses to defer, 
    future::wait_for == ```std::future_status::ready```
    - **very tricky, cuz sometimes it does work!** 
      ```cpp
      #include <chrono>
      #include <future>   //std::async
      #include <thread>   //std::this_thread
      using namespace std::chrono_literals; 
      void f(){std::this_thread::sleep_for(1s);}
      int main(){
          auto fut = std::async(f); 
          //auto fut = std::async(std::launch::deferred,f); 
          while (fut.wait_for(1s) != std::future_status::ready){}
        }
      ```
    - So you should check if the ```std::future_status::deferred```
      ```cpp
      if (fut.wait_for(0s) == std::future_status::deferred) ...
      ```


### Task vs threads
- Motivation: Imagine we want to compress a file in a separate thread, then return file name and size once we're done. 
  - If we use std::thread, the traidtional way, 
    1. lock mutex
    2. we need shared_variables for storing the new values
    3. use a condition_variable to wake up the main thread. 
  - If we want to return 100 different values in different points in time, this method is not practical
- std::future will handle the mutex, condition_variable for u. 

## Concurrent Object
- std::atomic<bool> 
  ```cpp
  #include <atomic>
  std::atomic<bool> if_write_data_(true); 
  if_write_data_ = false; 
  ```
  - ```std::atomic``` is for concurrent, not designed for special registers. Special registers should use volatile
    ```cpp
    volatile x;
    auto i = x
    i = 1; 
    i = 2; 
    ```
    - auto here deduces to int, because it drops cv-qualifiers
      - volatile means no optimization
      - volatile is reserved for sensors, printers, network ports, normal memories. Memory-mapped I/O
    - imagine replacing the above with ```std::atomic```
      - those two would be "redundant load (read), and store (write)"
      - so they can be optimized. 
    - If you should use ```std::atomic``` but instead you use ```volatile```, 
      - values might be changed externally
      - You get some random value while reading and writing to the same value
      - this is called "Data race"
    - **But you can have volatile std::atomic<int>**, which is: atomic can be changed externally any time, but each thread has to change it atomically. 
  - Other implementation details
    - std::atomic does not use mutex internally
    - std::atomic uses RMW hardware operations. 
    - std::atomic ensures sequential consistancy
  - ```std::atomic``` restrictions: 
    1. cannot be copied (ctor, =), or moved (ctor, =)
      - Because on hardware it's very difficult to read the value and write to another register atomically. 
    2. needs special load and store because of the above restriction
      ```cpp
      std::atomic<int> x(1); 
      std::atomic<int> y(x.load()); 
      y.store(x.load()); 
      ```
## Make const function thread-safe 
- There're scenarios where const member function modifies a mutable object, and this function is called by different threads
- So you 
  - **Use a std::atomic, if there's only one memory locations requiring synchronization**, as std::atomic is less expensive than a lock acquiring and releasing
    - an atomic num is **only movable, not copyable** 
  - **use a lock, if there are more than one memory locations requiring synchronization** 
    - **release and acquiring are non-const members**, so the lock has to be declared as mutable
    - **a lock is only movable, not copyable** 
  - E.g of good example: lock used for managing more than one synced variable 
    ```cpp
      class Widget{
          public: 
          int readValue() const{    // declared const as we're telling user that we're only reading value. But actually, we want to cache value at the same time if it's not there. 
             std::lock_guard<std::mutex> guard(mtx); // we place a lock here, because there're more than one vars to worry about!
             if (cacheValid) return val; 
             else{
                val = expensive_calculation(); 
                cacheValid = true; 
                return val; 
               }
            }

          private: 
          mutable std::mutex m;     //it's mutable because lock and release are NOT const member functions. 
          mutable int val; 
          mutable bool cacheValid = false;  // This value might be flipped multiple times. 
        }
    ```
  - E.g, bad example: using std::atomic on two synched vars: 
    ```cpp
      int readValue() const{
         if (cacheValid) return val; 
         else{
            val = expensive_calculation(); 
            cacheValid = true;    //if thread 1 and 2 are both here, there'd be more CPU usage!
            return val; 
           }
      }
      std::atomic<bool> cacheValid = false; 
      std::atomic<int> val; 
    ```


