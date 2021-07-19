[Chinese Version](https://github.com/xiaoweiChen/Cpp_Concurrency_In_Action/tree/master/content)

========================================================================
## Concurrency
========================================================================
1. Motivation: Greatest thing of C++ is concurrency in STL, which provides a standardized behavior
2. There's hardware & software threads: 
  - hardware threads: usually more than one per core. 
  - Software threads: operating system manages this. 
    - Possible to have more software threads than hardware threads
    - schedulers will schedule. When one thread is blocked, another unblocked thread will be executed. 
    - ```std::thread``` is Cpp API for accessing lower level software threads (pthreads, Windows' threads)
3. Terms
  - Asynchronous means: you can do something else while waiting. Synchronous means: you have to wait there while something is being executed. 
4. History
  - C++11 is when the nice API came about
    - in C++98, no formal memory-model was proposed. So you have to use C-APIs or compiler specific API
    - C++ include: ```std::thread, std::unique_lock, std::atomic```
    - Based on Boost implementation. Then boost started accomodating to STL as well
    - RAII is also quite important here.
    - **we have a memory-model, and raw atomic operations for manipulating bits, bytes, and synchronization**
    - **You don't pay for what you don't get, most of the time**
      - but contention on mutices could be problematic.
5. Context switching 
  - Single core machine can do **task switching** (or context switch) on a core for having a "quasi" multi-threaded behavior
    - Multi-core machines need this as well, 
      - so you have many background processes running, e.g, word, web browser. 
  -  A process or a thread? 
    1. process:
      - **Cons** 
        1. interprocess communication is tricky
          - added protection from OS, to prevent changing data of another process
        2. info sharing may generate overhead
        3. overhead on starting and managing multiple processes.
      - **pros**: 
        1. safer concurrent code. 
          - Erlang's concurrency is based on this, and is very successful
        2. Run on different machines
    2. Threads: 
      - Pros: 
        1. Threads have the same address space
          - meaning memory could be shared
        2. communication is much easier, without all the data protection
        3. C++ doesn't have intrinsic suport for interprocess communcation
        4. Now the free lunch is over
          - Before, we just need to have more and more cores on a processor, and more processes can be run at the same time
      - Cons: 
        1. Too many threads will take up too much stack-space
          - quite common, one thread has 1MB stack space, on 4GB RAM
          - thread pool can help, for handling say too many TCP connections.
        2. Code is more complicated
          - **DON'T USE MULTI_PROCESS AT THE BEGINNING, unless the gains are larger**

6. Asynchronous programming vs multi-threaded programming: they're two different models. **multi-threading is about Workers vs asynchronous programming is about tasks.** 
    1. In multi-threading programming, we focus more on the thread themselves. 
    2. Async means having multiple functions running at the same time, however, they don't have to be synchronous!
    3. Analogy: 
        1. Synchronous: you set a timer, cook an egg, wait, then set a timer, boil some water
        2. Asynchronous one thread: you set a timer, cook an egg, and while waiting, you set a timer and boil some water, then wait. 
        3. asynchrouns multi-threaded: one cook set a timer cook an egg, then do something else; another cook boil some water, then do something else. 

7. Invariant is a statement that's always true about a data structure. 
    - Like "A node in linked list always points to a different node, and that node will point back to the original node. 

8. race condition means: the outcome of a variable in a thread depends on the ordering of two threads.
    - Difficult to debug cuz they can totally disappear.
    - Will cause undefined behavior
    - **One potential problem is: passing a pointer to mutex-protected variables out to caller functions**
        - Problematic cuz other functions can modify them later without mutexes
9. Mutex and lock free methods. There's also "transactions" to modify data, just like a transaction in data base, which will restart if a trasaction is failed.

## Mutexes and Lock
1. do ```std::lock_guard<T>``` calls ```.lock()``` and ```.unlock()``` methods from a ```mutex```. It was designed for mutex.
2. ```scoped_lock```: lock two mutexes in a deadlock-free way
    ```cpp
    class Employee{
      public:
        std::mutex mtx_;
        int id;
    };

    int main(){
      Employee e1, e2;
      std::scoped_lock lock(e1.mtx_, e2.mtx_);
      cout<<e1.id<<e2.id;
    }
    ```
    - **deadlock avoidance algorithm is automatically given!**
    - non-copyable, RAII

========================================================================
## threads and join
========================================================================
- Basics: create a thread, put a callable in there -> the thread is "joinable" -> join the thread if you want to wait for it to finish, or detach it if you want it to run in the background

- std::thread 
	- by default there's a main thread.
  - thread: default ctor is a new thread object that does not represent a thread
    ```cpp
    std::thread t;
    std::thread t2 {func, arg};   //a new "thread of execution"
    t = std::move(t2);
    ```
  - overhead of creating std::threads? - system dependent. So use thread_pool if you can.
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
    - Functor:
      ```cpp
        class Func{
          void operator()() const{
          }
        };
        Func f;
        std::thread th1(f);
        std::thread th2(Func());    // ERROR: This is most-vexing parse:
        std::thread th3{Func()};    // Works :)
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
- when referencing data from the outside:
  - **smart pointer or ref: make sure the object is stored as a class variable, or at least persists beyond the lifetime of the thread.
** 
- join() 
  - clears up any storage allocated to the thread
  - can only be joined once, so **this is important: **: ```if(th.joinable())```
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
  - after detach, the thread object is not joinable any more.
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
      - Or  a file editor, which starts a thread for a window. the window can terminate on its own. 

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
    #include <future>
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
    - Cautions
    1. For threadRAII, You might see multiple destructor msgs, if you're in a dynamically allocated container.

    - For cons, use shared future, whose **shared_state is known by all shared_future, like a better version of notify_all** 
    ```cpp
    std::promise<void> p; 
    void react(); 
    void detect(){
       std::shared_future<void> fu = p.get_future(); 
       std::thread t1(
        [fu]{
        fu.wait();  // wait not needed, use get()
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
### std::hardware_concurrency
1. ```int i = std::thread::hardware_concurrency();``` returns the max available threads.
    - maybe num of cores on a multi-core machines. And this will be 0 if the info is not available.


### Uses of ```std::this_thread::get_id()```
1. shared thread_local storage: remember only a static member function / global function can be passed into C as a callback? You can store some thread_local data there: 
    ```cpp
    std::map<int, double> storage; 
    ...
    storage.at(std::this_thread::get_id()) = ...
    ```
2. Make different thread do different work 
    ```cpp
    // thread 1: 
    std::thread::id master_thread_id = std::this_thread::get_id(); 
    // All functions: 
    void func(){
      if (std::this_thread::get_thread_id() == master_thread_id){
        do_master_work(); 
      }
      else{
        do_common_work(); 
      }
    }
    ```

========================================================================
## Condition Variable
========================================================================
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
      // lock is still locked here
      // process with mtx being locked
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
      - Drawback: 
        1. Bar may not aquire the lock! 
        2. you set a bool, but also do notifying! Not clean

    3. ```std::promise & std::future```
      ```cpp
     std::promise<void> p;
     void Foo(){
        ...
        p.set_value(); 
     }

     void Bar(){
        p.get_future().wait();    //wait not needed, use get() instead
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

- std::move with ```std::thread```
    ```cpp
    #include <iostream>
    #include <thread>
    #include <chrono>
    #include <cassert>

    using namespace std::chrono_literals;
    using namespace std; 

    void func(){
        for (int i = 0; i < 10; ++i){
            cout<<"func"<<endl;
        }
    }

    std::thread ret_th(){
        std::thread t3(func); 
        cout<<"haha2"<<endl;        // see this first
        std::this_thread::sleep_for(2s); 
        cout<<"haha3"<<endl;        // see this after func is done.  So t3 is executed right after we create it!
        return t3;   
    }

    int main()
    {
        // Case 1
        std::thread t1(func);
        std::this_thread::sleep_for(2s); 
        cout<<"haha"<<endl;
        std::thread t2 = std::move(t1);     // func is done, won't see func executed again. 
        t2.join(); 
        
        //case 2 return a thread
        auto t3 = ret_th();
        t3.join();
        
        //case 4 asssigning a thread to a joinable thread -> termination 
        t1 = std::thread(func);
        t1 = ret_th();              // termination!
        t1.join(); 
        return 0;
    }
    ```
    - Error "terminate called without an active exception"
        1. Happens when thread is terminated while **still in a joinable state**
        2. A thread is not joinable when:
            1. default constructed
            2. moved from
            3. join() was called
            4. detach() was called
        3. **remember, when a thread is done executing, it's in a JOINABLE state!**

- future::wait(): blocks until result becomes available
  - ```valid() == true``` (shared_state)
- std::thread::native_handle
  - returns the handle to the thread, defined by the compiler, working with pthread functions. 
  - access to POSIX threads (pthreads)
    ```cpp
    pthread_getschedparam(t1.native_handle(), &policy, &sch);
    ```
- spinlock vs mutex: mutex will have thread scheduling, when going out of a quantum, other threads will execute on the core. spin lock: always waits in a loop, good when wait time is shorter than the quantum

========================================================================
## Thread Pool 
========================================================================
1. simplest "thread pool": good for tasks that don't rely on other threads.
  ```cpp
  #include <thread>
  #include <vector>
  #include <iostream>
  #include <functional>
  #include <algorithm>

  int main(){
      std::vector<std::thread> thread_vec;
      for (unsigned int i = 0; i < 10; ++i){
          thread_vec.emplace_back(
              std::thread([]{std::cout<<"Hello"<<std::endl;})
          );
      }

      std::for_each(thread_vec.begin(), thread_vec.end(), std::mem_fn(&std::thread::join));
  }
  ```

2. threadpool: fixed num of threads, saves on overhead for thread creation, (which might be expensive).
  - Notes
    - future: can I bind a class function? yes. 
    - class function can modify class members?
    - Can I use this on decoder?
  - Code
    ```cpp
    #include <vector>
    #include <queue>
    #include <memory>
    #include <thread>
    #include <mutex>
    #include <condition_variable>
    #include <future>
    #include <functional>
    #include <stdexcept>

    class ThreadPool {
    public:
        ThreadPool(size_t);
        template<class F, class... Args>
        auto enqueue(F&& f, Args&&... args) 
            -> std::future<typename std::result_of<F(Args...)>::type>;
        ~ThreadPool();
    private:
        // need to keep track of threads so we can join them
        std::vector< std::thread > workers;
        // the task queue
        std::queue< std::function<void()> > tasks;
        
        // synchronization
        std::mutex queue_mutex;
        std::condition_variable condition;
        bool stop;
    };
     
    // the constructor just launches some amount of workers
    inline ThreadPool::ThreadPool(size_t threads)
        :   stop(false)
    {
        for(size_t i = 0;i<threads;++i)
            workers.emplace_back(
                [this]
                {
                    for(;;)
                    {
                        std::function<void()> task;

                        {
                            std::unique_lock<std::mutex> lock(this->queue_mutex);
                            this->condition.wait(lock,
                                [this]{ return this->stop || !this->tasks.empty(); });
                            if(this->stop && this->tasks.empty())
                                return;
                            task = std::move(this->tasks.front());
                            this->tasks.pop();
                        }

                        task();
                    }
                }
            );
    }

    // add new work item to the pool
    template<class F, class... Args>
    auto ThreadPool::enqueue(F&& f, Args&&... args) 
        -> std::future<typename std::result_of<F(Args...)>::type>
    {
        using return_type = typename std::result_of<F(Args...)>::type;

        auto task = std::make_shared< std::packaged_task<return_type()> >(
                std::bind(std::forward<F>(f), std::forward<Args>(args)...)
            );
            
        std::future<return_type> res = task->get_future();
        {
            std::unique_lock<std::mutex> lock(queue_mutex);

            // don't allow enqueueing after stopping the pool
            if(stop)
                throw std::runtime_error("enqueue on stopped ThreadPool");

            tasks.emplace([task](){ (*task)(); });
        }
        condition.notify_one();
        return res;
    }

    // the destructor joins all threads
    inline ThreadPool::~ThreadPool()
    {
        {
            std::unique_lock<std::mutex> lock(queue_mutex);
            stop = true;
        }
        condition.notify_all();
        for(std::thread &worker: workers)
            worker.join();
    }
    ```
    - ```thread_pool``` must need you to **catch the future, and wait for things to finish**. Also, **the overhead of thread_pool might be high, compared to GPU**
        ```cpp
        // summing over a vector using the "block" method with the threadpool, assuming at least 1 thread is available. Public method for testing. 
        // CAUTION: it can be slower than std::accumulate, Please do some speed profiling on your machine.
        double multi_threaded_sum(const std::vector<double>& vec);

        double Particle_Filter::multi_threaded_sum(const std::vector<double>& vec){
            unsigned int num_threads = thread_pool_ -> get_size(); 

            std::vector<double> results(num_threads);
            std::vector<std::future<void>> fut_vec;     // why void?
            for(unsigned int id = 0; id < num_threads; id++){
                auto func = [&results, &vec, id, num_threads]{
                        for(auto start = id; start < vec.size(); start += num_threads){
                            results.at(id) += vec.at(start);
                            }
                        };
                fut_vec.emplace_back(thread_pool_ -> enqueue(func)); 
            }

            for (auto& fut : fut_vec) fut.get();
            auto sum = std::accumulate(results.begin(), results.end(), 0.0);
            return sum;
        }

        ```

3. About destruction with thread_pool
  1. destruct the objects first, then the thread pool
  2. when destructing objects, stop the loops first. 
    - certain tricks are useful: 
      1. have a stop variable
      2. if you have another loop internally, make sure it can get out too.
4. Cautions: 
  1. You need a while loop in the main function to make sure your objects don't get destructed
  2. future.get() will wait till when the function gets updated. So if you have a while loop at the end, you might be screwed
  3. Destruction could be tricky for threadpool 
    - In a class, destruction order is the order in **declaration**
    - if your task has a while loop inside, you must know how to terminate it properly. 
      - throwing an exception if necessary
    - If your threadpool has tasks from two different objects, then you must terminate the two objects first
      - **If their destructions are dependent on each others', then don't use threadpool** 
    -tricks: 
      - use a std::unique_ptr, if you need to free raw pointers. That will ensure destruction sequence.
      - **you can explicitly call destructor on unique_ptr** without worrying about double freeing
      - If you haven't initialized unique_ptr, dtor won't be called 
    
        
### Segmenting an array into Blocks 
1. A simple block implementation of threads:
  ```cpp
  #include <iostream>
  #include <thread>
  #include <vector>
  #include <algorithm>
  #include <functional>
  #include <numeric>

  using namespace std;

  // parallel accumulation: a vector is segmented into blocks, block has n threads.
  // n = 2 if returned is 0 or 1; or n = length(vec) if we don't have many elements.
  // Or n = std::thread::hardware_concurrency() - 1 since you already have a thread.
  // Too many threads = lots of context switching
  // We store the result of each block, then we sum them up.

  int main()
  {
      std::vector<int> test_vec {1,2,3,4,5,6,7,8,9,10};
      unsigned int num_hardware_threads = std::thread::hardware_concurrency();
      unsigned int num_threads = std::min((num_hardware_threads == 0 || num_hardware_threads == 1)? 2 : num_hardware_threads - 1, (unsigned int) test_vec.size());

      std::vector<int> results(num_threads);
      std::vector<std::thread> thread_pool;
      for(unsigned int id = 0; id < num_threads; id++){
          thread_pool.emplace_back(
              std::thread(
                  [&results, &test_vec, id, num_threads]{
                      for(auto start = id; start < test_vec.size(); start += num_threads){
                          results.at(id) += test_vec.at(start);
                      }
                  }
              )
          );
      }
      std::for_each(thread_pool.begin(), thread_pool.end(), std::mem_fn(&std::thread::join));

      auto sum = std::accumulate(results.begin(), results.end(), 0);
      cout<<sum<<endl;
      return 0;
  }

  ```

>>>>>>> 42c2ac6cef0e7ccf45abfd06184d1cb2b2949c8e

========================================================================
## Std::future, Std::Promise makes a "task"
========================================================================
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

========================================================================
## Std::packaged_tasks(C++11)
========================================================================
1. Basic Usage: you create a future, then designate it to another thread
    1. packaged_task can wrap around a callable, i,e, a lambda, a regular function
        - **you must start it on a thread**
        - **movable, not copyable, just like promise**
    2. ```std::packaged_task``` and ```std::promise``` both can return a future.
    3. ```std::packaged_task``` will store the result in an internal shared state, so ```std::future``` can read it.
    4. Canonical use of packaged_task with a regular function
      ```cpp
      #include <iostream>
      #include <thread>
      #include <future>
      int addNumbers(int a, int b) {
        return a + b;
      }
      int main() {
        std::packaged_task<int(int, int)> pt(addNumbers);
        std::future<int> fut = pt.get_future();
        std::thread t(std::move(pt), 1, 2);     //You have to launch it.
        t.join();       // first wait for the thread to join, then get the result
        fut.get();       // wait for the task to finish
        std::cout << "The result is: " << fut.get() << "\n";
      }
      ```
    5. packaged_task with lambda
      ```cpp
        #include <iostream>
        #include <future>
        #include <thread>

        int main() {
          std::packaged_task<int(int, int)> pt(
            [](int a, int b){return a+b;}
          );
          std::future<int> fut = pt.get_future();
          std::thread t(std::move(pt), 1, 2);     //You have to move the packaged_task into the thread
          t.join();       // first wait for the thread to join, then get the result
          fut.get();       // wait for the task to finish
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

========================================================================
## Std::async
========================================================================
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

- Wait (TODO) (std::future)
  - wait_for
    ```cpp
    do{
      status = future.wait_for(std::chrono::seconds(1));    // release after 1s, or the result becomes available
      if (status == std::future_status::deferred) {
            std::cout << "deferred\n";
        } else if (status == std::future_status::timeout) {
            std::cout << "timeout\n";
        } else if (status == std::future_status::ready) {
            std::cout << "ready!\n";
      }while (status != std::future_status::ready); 

    future.get(); 
    ```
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

========================================================================
## Comparisons
========================================================================
1. ```std::async``` vs ```pacakged_task``` vs ```std::promise```
    1. ```packaged_task``` is like ```std::function```, but stores result in a future, with ```shared_state```, so it can be run asynchronously.
    2. ```std::async``` automatically launches on certain thread, while packaged task can be launched on any thread.
        ```cpp
        // async
        auto as = std::async(std::lauch::deferred, sleep);
        cout<<"hehe"<<endl;     //even though as is deferred, we can still see this instantly
        // this will block
        as.get();

        // packaged_task
        std::packaged_task<int ()> task(sleep);
        auto fut = task.get_future();
        task();      // explicit invokation
        cout << "heee"<<endl;     // this will have to wait since we launched in main thread.
        cout<<fut.get();          //this will print the final value.
        ```

    3. ```std::async``` doesn't need to be invoked, ```std::packaged_task``` does. **Also, invoke the program before calling fut.get()!!**
    4. ```std::future``` from ```std::async``` destruction will block the main thread. that from ```std::packaged_task``` won't
        ```cpp
        bool get_pizza(){
          std::this_thread::sleep_for(10s);
          return true;
        }
        std::future<bool> get_pizza_as = std::async(get_pizza);
        if (need to go)
          return;     // block even tho there's no block!
        ```
        - Reason is:
            1. cpp requires the last reference of shared_state of ```std::promise - std::future``` pair must finish executing before destruction.
            2. ```std::packaged_task``` needs explicit invokation, like a function, so that's explicit.
            3. ```std::promise``` just sets a value, ```std::future.get()``` from ```std::promise``` will block, but that's quite explicit. if not called ```std::future.get()```, no blocking.
                ```cpp
                std::promise<int> pr;
                auto fut = pr.get_future();   // if exit here, no blocking.
                fut.get();
                ```
            4. But ```future = std::async()``` will start immediately or a bit later, so it is hidden. Destruction will block even without ```future.get()```

    5. As a summary, ```std::packaged_task``` is a wrapper that calls a function, and "sets" the result to future (thru its internal ```std::promise```). ```std::async``` calls ```std::packaged_task``` automatically on a different thread.

2. ```std::packaged_task()``` converted to ```std::function<void()>```?. There's no explicit conversion, but there's a trick
      ```cpp
      #include <vector>
      #include <functional>
      #include <future>
      // #include <>
      int main () 
      {
          std::vector<std::function<void()>> vec;
          using task_t = std::packaged_task<int()>; 
          task_t task( [] { return 100; } );
          auto future = task.get_future();        // will work even after moving. 
          vec.emplace_back( std::move(task) );       // ERROR: you're still passing packaged_task into std::function, which is non-copy-construstible.
          vec.emplace_back([t = std::make_shared<task_t>(std::move(task))]{
            // with a shared ptr, this lambda is copy-constructible. 
            (*task)();    // calling function inside, this is the trick to make a std::function.
          })
      }
      ```
      - of course you may want to get the ```std::future``` of ```packaged_task```. 
          - even though we have moved ```packaged_task```, we can still see the valid result. [See here](http://scottmeyers.blogspot.com/2013/03/stdfutures-from-stdasync-arent-special.html)
          - ```std::future``` can be moved into a shared_future too, so the data channel cannot store its result in either ```std::future```, or ```std::promise```. **Instead, it's stored in shared state.**. That's the reason why we can still get a valid result back. 
      - do ```std::bind(std::forward<F>(f), std::forward<Args>(args)...)``` before making the packaged_task, this way we can have empty argument list.


========================================================================
## Concurrent Object
========================================================================
### Thread safe queue
1. queue never pops (mutex not acquired) - wait condition
    - why? conditional variable not waken up? - because if queue push happens before queue_pop (on a different thread), then push's notify_one has no effect on pop. 
    - This may cause hanging if we have complex destruction order, because only explicitly calling destructor can "unblock this"
      - say we have object A that uses ```threadsafe_queue```. A has to be destructed before ```threadsafe_queue```, because it has an infinite loop which has to be stopped first by A's own signal. If ```threadsafe_queue``` gets destructed, the infinite loop may keep running and hits a segfault. 
      - in that case, we want to have an "stop()" function that the user can use to notify ```threadsafe_queue::pop``` to get out of the wait. 

### Thread-safe Stack
1. Race Condition Inherent to ```std::stack```
    - e.g
        ```cpp
        #include <iostream>
        #include <stack>
        #include <vector>
        int main()
        {
            std::stack<std::vector<int>> s;
            s.push(std::vector<int>{1,2,3});
            // race condition may happen here, since we're saving and modifying non-atomically
            auto vec = s.top();
            s.pop();
            return 0;
        }
        ```
    - Rationale: the designers of ```std::stack``` deliberately broke this "top and pop" into two separate operations, cuz copying during ```top()``` may fail, due to memory constraits. (```std::bad_alloc``` exception). So if there's an exception, at least data is still on stack.
    - **But we need atomic top and pop to avoid race!**
2. How to save this?
    1. Not gut: pass in reference: this requires assignment operation, which may not be supported
        ```cpp
        stack.pop(vec);     //stores the result in vec.
        ```
    2. Not gut: requires no-throw copy ctor or move ctor. This directly requires the user to be responsible, but not ideal.
        - run time detect if a type is no throw: ```std::is_nothrow_copy_constructible```, ```std::is_nothrow_move_constructible```
    3. Not gut: Return a pointer:
        - memory management is tricky: lib will be in full control of the object.

========================================================================
## atomic
========================================================================
0. Motivation
    - ```std::atomic``` is much smaller than ```std::mutex```, cuz mutex is operation system level, generating a lot of code
    - use ```std::atomic<T>::is_lock_free``` to check if a type is lock free
         ```cpp
          a.is_lock_free()
         ```

1. Basic Usage: std::atomic<bool> 
  ```cpp
  #include <atomic>
  std::atomic<bool> if_write_data_(true); 
  if_write_data_ = false; 
  ```
2. ```std::atomic``` restrictions
  1. It's for concurrent, not designed for special registers. Special registers should use volatile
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
  2. ```std::atomic``` restrictions: 
    1. cannot be copied (ctor, =), or moved (ctor, =)
      - Because on hardware it's very difficult to read the value and write to another register atomically. 
    2. needs special load and store because of the above restriction
      ```cpp
      std::atomic<int> x(1); 
      std::atomic<int> y(x.load()); 
      y.store(x.load()); 
      ```
  3. Other implementation details
    - std::atomic does not use mutex internally
    - std::atomic uses RMW hardware operations. 
    - std::atomic ensures sequential consistancy
3. Atomic Container 
  - std::atomic<std::string> doesn't exist
    - not trivially_copyable
    - trivially copyable = continguous storeage, arrays.
  - std::unique_ptr cannot be atomic because it's not copyable
  - std::shared_ptr can be atomic. 
    - But there's a bunch of atomic operations shared_ptr can do [see here](https://en.cppreference.com/w/cpp/memory/shared_ptr/atomic)
    - std::shared_ptr's control block is atomic, but not the resource. 
    - ```value = std::atomic_load(ptr)``` atomically loads the ptr

4. Theory: Closer look at std::atomic. 
    1. everything is built on top of std::atomic_bool. which can be used to build a lock
      - it's very basic, don't use it. 
    2. std::atomic is a template, has load(), store(), assignment
      - assignment: returns a copy of the value, not a reference, (otherwise race condition is easy)
        - can be used for implicit type conversions
      - store: essentially the same as assignment
    3. std::atomic may have locks(TODO)


5. compare_exchange(T& expected, T desired): 
    1. this is compare and swap (CAS) in cpp. if value is expected, load desired, and return true. Else, store the actual value in expected, and return false.  (Note, it's T&)
    2. ```compare_exchange_weak()``` can return false spuriously, even though the actual value **is equal to the expected**. In a while loop it should be fine. 
    3. ```compare_exchange_strong()```
    4. std::mutex simple implementation 
        ```cpp
        #include <iostream>
        #include <atomic>
        #include <thread>
        #include <chrono>
        using namespace std;
        using namespace std::chrono_literals; 

        int main()
        {
            std::atomic<bool> rico_mtx(false);      //note deleted: std::atomic<bool> rico_mtx = false; 
            int sum = 0; 
            auto func = [&rico_mtx, &sum]{                  //note: NOT rico_mtx&! pay attention to the position of &
                            bool expected = false;          // You must have a separate variable to store the actual value
                            while(!rico_mtx.compare_exchange_weak(expected, true));     //you can use compare_exchange_strong as well
                            for (int i = 0; i < 10; ++i){
                                ++sum; 
                                std::this_thread::sleep_for(10ms);     
                            }
                            rico_mtx = false; 
                        }; 
            std::thread th1(func); 
            
            std::thread th2(func); 
            
            th1.join(); 
            th2.join(); 
            cout<<sum<<endl; 
        }
        ```

========================================================================
## Memory Model
========================================================================
0. Motivation: 
    1. Shared memory has to be accessed in a certain order.
    2. Before C++11, primarily everything is on single-threaded apps.
    3. Pthreads lib assume no data race. Also, it's faster because **it has more relaxed rules**. However, pthreads are **not** guraranteed to work on every single compiler in the same way. Therefore, ```std::thread``` should be implemented as a non-third-party lib
        - C++ 11 added memory model, threading, atomics,mutexes Before, it could be only done in POSIX, BOOST, or Windows Thread API
    4. reordering of operations can happen during compilation stage. Or, because writing to memory takes longer than reading from shared memory, there's a store buffer for writing which writes to memory altogether. This is due to **optimization**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/122623940-eacaff80-d052-11eb-9cae-e71d56cb5101.png" height="400" width="width"/>
        <figcaption align="center">Simplified Modern Chip Architecture</figcaption>
        </p>

        ```
          X=5;
          Y = "go go go";
          X= 9;

          ->
          Y = "go go go";
          x = 9;
        ```
        - Therefore, it's possible that Y (which may be atomic) can be ready before X (which may/may not be atomic)

1. ensuring sequential consistency across multiple threads are costly. (or just on one thread?)
    1. code optimization by compiler
    2. instruction reordering 
    3. write buffers in processors
2. Need guarantee that write to one var by a thread must be visible to another 
    1. atomic variables = volatile in Java
    2. memory_order_seq_cst
      ```cpp
        std::atomic<int> a;
        a.store(12, std::memory_order_seq_cst); // memory order sequential consistent, the easiest, the default, and ensures a single-threaded "sequential consistency"
        int b = a.load(std::memory_order_seq_cst);
      ```
    3. 6 orders. Note that **all these memory_orders are just for operations on THE SAME object!!**
        1. memory_order_relaxed
        2. memory_order_acquire
        3. memory_order_release
        4. memory_order_consume
        5. memory_order_acq_rel
        6. memory_order_seq_cst
    4. seq_cst is the default, an


3. what is memory fence? aka memory barrier, instruction that guarantees that a CPU execute an instruction before another, 
4. CAS: compare and swap    
    ```cpp
    CAS(*val, expected, newval){
        if (*val == expected)
            expected = new val; 
            return 0; 
        else{
            return 1;
        } 
    }
    ```

    - Implement mutex: 

    ```cpp
    Lock(*mutex){
        while(CAS(mutex, 1, 0));    // if another lock has called, this will wait. 
    }
    
    Unlock(*mutex){
        *mutex = 1;     // set the value to 1.  
    }
    ```
5. Locks for synchronization is slow. Atomic is a lot faster. ```memory_order``` enum forbids the reordering of Memory access 
    - the default is ```memory_order_seq_cst```, which generates a memory fence after every single load/ memory barrier.
    - relaxed: no restrictions. i.e, atomic store, and load  are **still atomic actions**, but they can actually happen in any arbitrary order on a single thread, doesn't have to obey the order in the source code at all. 
        ```cpp
          // Thread 1:
          r1 = y.load(std::memory_order_relaxed); // A
          x.store(r1, std::memory_order_relaxed); // B
          // Thread 2:
          r2 = x.load(std::memory_order_relaxed); // C 
          y.store(42, std::memory_order_relaxed); // D
        ```
        - You may still see r1 == r2 ==42, since it's possible to have ```D>A>B>C```
    - E.g, can be used in implementing a counter, where we only care if the total count has passed a value. So that requires adding atomically, but not and ordering or synchronization.
    - The other models will generate fences on load, store operations on the same thread
    - I tested with my compiler, seems that ```memory_order_seq_cst``` was always enforced...

========================================================================
## Make const function thread-safe 
========================================================================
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

========================================================================
## Design Thoughts
========================================================================
### Deadlocks
1. Tricky deadlock
    ```cpp
    class Foo{
      public: 
        int data; 
        std::mutex mtx_; 
    }; 

    void exchange_data(Foo& f1, Foo& f2){
      // usually, locking two locks (for two separate things) following a specific order will work, but in this case it's prone to deadlock
      f1.mtx_.lock(); 
      f2.mtx_.lock(); 
      std::swap(f1.data, f2.data);  
      f1.mtx_.unlock(); 
      f2.mtx_.unlock(); 
    }

    // here's the deadlock: it might be that f1 and f2 locking at the same time. and each is waiting for the other to release. 
    Foo f1, f2; 
    std::thread t1(exchange_data, f1, f2);
    std::thread t2(exchange_data, f2, f1);
    ```
    - one problem with mutex is contention - threads trying to grab the same lock, to gain access to the same lock. First versions of Linux had one global kernel lock, and there was a lot of contention. Fine-grained locks are better.  

2. ```std::lock``` to avoid deadlocks
    - ```std::lock``` can emit exceptions. 
        - why exception? ```std::mutex``` is locked before main()
        - will unlock when there's exception
        - **Recommended to use std::scoped_lock, RAII and doesn't need lock_guard**
        - example with ```lock_guard and std::adopt_lock```
            ```cpp
            void foo(Obj& o1, Obj& o2){
              if(&o1 == &o2) return; 
              std::lock(o1.m, o2.m); 
              // Transfer ownership of mutexes to lock guard, to make sure they will be unlocked at the end of scope
              std::lock_guard<std::mutex>(o1.m, std::adopt_lock); 
              std::lock_guard<std::mutex>(o2.m, std::adopt_lock); 
              //Do stuff
            }
            ```
3. ```std::mutex::try_lock()``` tries to acquire lock without blocking - if the mutex is being held by another thread, will return false. 
    ```cpp
    std::mutex mtx; 
    int i = 0; 
    void foo(){
      if (mtx.try_lock()){
        ++i;
        mtx.unlock(); 
        }
    }

    int main(){
      std::thread th1(foo);
      std::thread th2(foo);
    }
    ```

4. ```std::recursive_mutex``` allows multiple locking by the same thread
    - ```std::mutex``` is locked by the same thread again, deadlock with undefined behaviour.

5. Avoiding deadlocks:
    1. avoid calling 2 mutexes at a time. If so, do this in ```std::lock``` **However, if you write general-purpose code, you can't control it**
    2. use the same order to lock and unlock:  If you can find an order, technically this order will make sure you'll lock things in a sequence. The cost is you can't traverse in the other direction. 
      ```cpp
        list: node A -> B -> C
        thread 1 lock sequence: A -> B, 
        thread 2 lock sequence: B -> C
      ```

### Segmenting an array into Blocks 
1. A simple block implementation of threads:
  ```cpp
  #include <iostream>
  #include <thread>
  #include <vector>
  #include <algorithm>
  #include <functional>
  #include <numeric>

  using namespace std;

  // parallel accumulation: a vector is segmented into blocks, block has n threads.
  // n = 2 if returned is 0 or 1; or n = length(vec) if we don't have many elements.
  // Or n = std::thread::hardware_concurrency() - 1 since you already have a thread.
  // Too many threads = lots of context switching
  // We store the result of each block, then we sum them up.

  int main()
  {
      std::vector<int> test_vec {1,2,3,4,5,6,7,8,9,10};
      unsigned int num_hardware_threads = std::thread::hardware_concurrency();
      unsigned int num_threads = std::min((num_hardware_threads == 0 || num_hardware_threads == 1)? 2 : num_hardware_threads - 1, (unsigned int) test_vec.size());

      std::vector<int> results(num_threads);
      std::vector<std::thread> thread_pool;
      for(unsigned int id = 0; id < num_threads; id++){
          thread_pool.emplace_back(
              std::thread(
                  [&results, &test_vec, id, num_threads]{
                      for(auto start = id; start < test_vec.size(); start += num_threads){
                          results.at(id) += test_vec.at(start);
                      }
                  }
              )
          );
      }
      std::for_each(thread_pool.begin(), thread_pool.end(), std::mem_fn(&std::thread::join));

      auto sum = std::accumulate(results.begin(), results.end(), 0);
      cout<<sum<<endl;
      return 0;
  }

  ```


========================================================================
## Common Errors & Cautions
========================================================================
1. dangerous scenario: after detach, local variable is no more valid
  ```cpp
  void oops(int some_param) {
    char buffer[1024];
    sprintf(buffer, "%i",some_param);
    std::thread t(f,3,buffer); //you first have to convert char const* of char[] into std::string, which might finish after the function goes out of scope (undefined behavior)
    t.detach();
    }
  ```
2. std::thread will copy a variable, cuz its ctor has the same mechanism w ```std::bind```
  ```cpp
    std::thread(some_func, std::ref(data))
  ```
3. This happens when you "double-joining" a thread 
  ```
  terminate called after throwing an instance of 'std::system_error' what():  Invalid argument
  ```
4. throw error ```resource temporarily not available```?? **Must be you're trying to create too many threads!!**


