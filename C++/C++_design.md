## Idioms ------------------------------------------
### Copy and Swap idiom (TODO)
### Erase Remove Idiom
- remove a char using erase-remove idiom: 
  ```cpp
  str.remove(std::erase(str.begin(), str.end(), 'a'), str. end())
  ```
### pimpl idioms Example and explanation
- Motivation
  - If we have a lot of private data members in h file, every time we change them, we have to compile all the dependent files. 
  - By putting these data members in a class (Pimp, pointer to implementation), in cpp file, we have shorter compilation time
    - private data hiding technique called pimpl idiom.
  - The class is accessed thru an "opaque pointer" (pointer you cannot see thru). 
- Example and Explanation 
  - .hpp
    ```cpp
    class PRM{
    public:
        PRM();

        // Don't define the below, this is key!
        // we generally don't need dtor, but because of unique_ptr's quirk, we need to define it, hence defining all big 5. 
        PRM(const PRM& prm); 
        PRM& operator = (const PRM& prm); 
        PRM(PRM&&);
        PRM&& operator= (PRM&&);   // This is rvalue reference 
        ~PRM();     

    private:
        struct impl;    //Forward declaration. 
        std::unique_ptr<impl> pimpl;
    };
    ```
  - Eg
    ```cpp
    struct PRM::impl{   // This is a member of impl
      // We technically need all big 5, since ~impl() is  a must. But, we can get the code compile without them. 
      // However, if we don't have move, then we don't get performance boost. 
      // So still, it's better to have the big 5. 
      double map_x_max = 10;
      double map_y_max = 10;
      impl(double x, double y): map_x_max(x), map_y_max(y)
      {}
    };

    // Now let's define the special member functions that were not defined
    PRM::PRM(double x, double y):pimpl(new impl(x,y))  //initialize impl. you can also use std::make_unique
    {
        std::cout<<pimpl->map_x_max;//
        std::cout<<"hello";
    }
    
    PRM::PRM (const PRM& prm){
        *pimpl = *prm.pimpl;    // Making use of the default copy = from impl
        <!-- pimpl.reset(std::make_unique<impl>(*(prm.pimpl)));  -->    // This is wrong - not invoking impl ctor correctly
      }
    PRM::PRM (const PRM& prm){
        pimpl.reset(prm.pimpl)
      }

    // Must be here
    PRM::PRM(PRM&& prm) = default;      // Below is not needed, because the default will do move on unique_ptr, and unique_ptr will call the default move from Impl
    <!-- PRM::PRM(PRM&& prm){ -->
    <!--     pimpl=std::move(prm.pimpl) -->
    <!--   } -->
    // Must be here
    PRM& PRM::operator=(PRM && pimpl) = default;    // For the same reason above, below is not needed 
    <!-- PRM& PRM::operator=(PRM && pimpl){ -->
    <!--     pimpl = std::move(prm.pimpl)   -->
    <!--   }    //move assignment -->
    // Must be here
    PRM::~PRM() = default;    // IMPORTANT: This way std::unique_ptr in PRM can see the full definition of Impl
    //Needs to be defined after impl definition. The reason is unique_ptr's destructor looks for the full definition of impl, in comparison, raw pointer doesn't.
    // if define destructor in .h, it will be inline destructor, then it can't see the full definition of impl.
    ```
    - Notes: 
      - we declared dtor in hpp only, because: 
        - Dtor of Foo will call the destructructor of std::unique_ptr, which calls delete on the object
        - But before that, std::unique_ptr will first check if the pointee is an incomplete type (declared but not defined)
          - using static_assert
        - So to fix that, we need to let the dtor at least see the full definition of Foo::Impl
        - So just put the dtor after Foo::Impl
      - **We declared the move ctor, = in hpp only, and were required to define them after the struct definition**        
        - Because move will destruct the object upon exception in move constructio
        - So move will not call dtor, instead it will synthesize a similar code 
        - So for similar reasons, we should define them after the defintion
      - So we define our copy ctor, = as well
      - We shouldn't use std::shared_ptr, but if we did, none of the above will apply
        - **The difference is unique_ptr has destructor as its template type, for generating smaller code. That requires a complete type**
        - std::Shared_ptr does not demand complete type, and it's happy with not seeing the complete type, and having implicitly generated code only. 

- Pros and Cons
  - **Pro 1** Binary compatibility: binary interface is independent of the private fields, so changes to the implementation will not break dependent code
  - **Pro 2** shorter compilation time
  - **Cons 1** more complex maintenance
  - **Cons 2** Hidden implementation cannot be inherited?? //TODO
        

### RAII (Resource Acquisition is Initialization, RA double I)
1. Resource allocation is done during object creation, especially initialization. Resource is released during destruction. 
**The essense of RAII is to give ownership of a heap-allocated object to a stack-allocated one.**
    - Resource: **allocated memory, locked mutex, thread execution, open file**
2. Resource allocation must succeed for resource allocation to succeed. If and only if the object is alive, the resource is being held. 
3. **Stack-Unwinding: all destructors of objects on the stack will be called, at the end of the enclosing scope, *in reverse order*, whether or not there are exceptions.**  
4. local variables will be destructed only if constructed fully, at the end of the function scope. Therefore, RAII makes memory management easier. 
5. Example
	```cpp
	std::mutex m; 
	void bad(){
		m.lock();       //acquire the lock without being in an RAII object
		do_something();     // If throws exception, lock will never be released
		if(!everything_good())
			return          // Lock will never be released during in early exit 
	}

	void good(){
		std::lock_guard<std::mutex> lk(m);  // acquire lock in an RAII object, which will be destructed regardless of exceptions.  
		do_something();                     //Even if there's an exception, lock can still be released.                           
		if(!everything_good()) return       // lock can be released by RAII object here
	}
	``` 

### Factory Method
https://sourcemaking.com/design_patterns/factory_method/cpp/2
https://sourcemaking.com/design_patterns/factory_method/cpp/1
1. Motivation: When you design a framework, you usually have the entire control flow. But in your framework, you might have instances of different subclasses of a baseclass (e.g, in a car's framework, you might have different subclasses of the "engine" class, like gasoline and disel. ), like **a factory makes products with the same public interface, but different internal workings.**
2. Core mechanism: 
  - **Static base class member function to manufacture subclass functions on demand.** 
    - sometimes, you may not need static function. Instead, you make an instance of the child class, and have an overloaded function to return a pointer to you
  - **Polymorphism for making different sub-class objects** 
    In your main code, you still need to have 
    ``` cpp
    BaseClass* engine = new Diesel(); 
    ```
**To create a new instance of an engine, which is directly related to the "polymorphism".** 
To make your design more elegant, you can **make a "factory function", instead of using new.** 
```cpp
class Engine{
    public: 
    // factory method.  why is this static? 
    static Engine* create_engine(int choice); 
};

Engine* Engine::createEngine(int choice){
    if (choice == 1) return new Diesel;
    else return new Gasoline; 
}

int main(){
    Engine* engine = Engine::createEngine(1);   // create a diesel engine. 
}     
```

### Singleton
1. Motivation: makes sure only one instance of the object can be created (like cache, etc.). 
2. **Mechanism: static keyword (the object persists.) + private constructor(so nobody can create it outside the class, like using new)**
3. Example: 
    ```cpp
    class Omnid_Group_Planner{
        public: 
            static Omnid_Group_Planner* getInstance(){  
            //static member functions can only access static member variables. 
                if(!object_ptr){
                    data = 1; 
                    object_ptr = new Omnid_Group_Planner(); 
                }
                return object_ptr; 
            }

            
            int getData(){return data; }
            void setData(int d){data = data; }
            
        private: 
			~Omnid_Group_Planner(){	//prevent unwanted freeing 
				 delete object_ptr;//TRAP: this will cause an infinite loop, as delete will call this destructor again.  
				object_ptr = NULL; 
				}
			Omnid_Group_Planner(const Omnid_Group_Planner&); // prevent copying it. 
			Omnid_Group_Planner& operator=(const Singleton&);	//prevent assigning it.  
            Omnid_Group_Planner(){data = 0; }
            ros::NodeHandle nh; 
            int data; 
            static Omnid_Group_Planner* object_ptr; 
    }
    
    //In main.cpp
    int main(){
        auto ogp_ptr = Omnid_Group_Planner -> getInstance(); 
        int data = ogp_ptr -> getData();  
    }
    ```
4. Best Practice
	

### Strategy
1. Motivation: you have 5 characters in the game, but each character has either an attack ability, or a jump ability, or both. Also, each person's attack/jump ability may or may not be different than others. 
 - In this case, inheritance of the same interface methods does not work well, because one character might not need that method.  
 - If you use abstract functions to make an interface, it does not work well either, because two characters may have the same ability. So you will end up implementing the same thing. 
Therefore, you want to use **inheritance** and **composition** at the same time. **Inheritance is to set a base class that may have those modules, composition is to include each different abilities using polymorphism. If one character does not have one, simply set the base class's ability pointer to null **  

2. Core mechanism: 1.**Inheritance for making the base classes for characters, modules** 2.**Polymorphism for passing in different modules and storing them in the same place in each character.  **

3. example 
    ```cpp
    // mob.cpp
    **//Be careful with forward declaration since it's circular reference**
        #include "ability.cpp"
        class Ability; 
        class Mob{
            public: 
                Mob(): ability_ptr(nullptr){}
                Void setAbility(A)
                int blood; 
            private:
    **//This is polymorphism that allows u to use the right ability**          
                Ability* ability_ptr;   
        }
        
    //ability.cpp
    **//Be careful with forward declaration since it's circular reference**
        #include "mob.cpp"
        class Mob；　
        class Ability{
            public: 
                virtual void performAbility(Mob* self, Mob*victim); 
        } 
        
        class Attack::Ability{
            public:
                virtual void performAbility(Mob* self, Mob*victim) {--victim->blood;}
        }
        
        
        class Jump::Ability{
            public:
                virtual void performAbility(Mob* self, Mob*victim) {++self->blood;}
        }
    //main.cpp
        #include "mob.cpp"
        #include "ability.cpp"
        
        Mob angry_pen(); 
        Mob happy_pen(); 
        angry_pen.setAbility(new Jump());   //use polymorphism to set ability. 
        happy_pen.setAbility(new Attack()); 
    
    ```
        
### Observer 
1. Motivation: when there is one "broadcaster" that needs to update all its subscribers (observers), This is the way to go.  
 - The broadcaster has an **array of observer pointers to store all observers**.  Pointers will allow polymorphism. 
  - Note that this is a **bi-directional structure**. observers calls the broadcaster's functions to add and remove itself from the vector. Broadcaster will call an observers's function about updates. 
  
2. Core Mechanisms: **referencing/pointers for notifying subscribers with updates & broadcasters for attachment, detachment**

3. Example 
```cpp
class Broadcaster{
public: 
    Broadcaster(){}
    attach(const Subscriber* ptr){observer_arr.push_back(ptr);}   // std::weak_ptr is better 
    detach(const Subscriber* ptr){
        auto itr = observer_arr(std::remove(observer_arr.begin(), observer_arr.end(), ptr), observer_arr.end());
    }
    updateAllObservers(int i){
        for (auto& ptr : observer_arr){
            ptr -> update(i);   //calling the observer's function to update.  
        }
    } 
private: 
    std::vector<Subscriber> observer_arr; 
}

class Subscriber{
public: 
    Subscriber(const Broadcaster& b){b_ = b; }
    bool update(int data){data_ = data;}
    virutal void detachMe(){b.detach(this); }
    virtual void attachMe(){b.attach(this);}
private: 
    int data_; 
    Broadcaster& b_; 
}

class LolSubscriber: Subscriber{
public: 
    LolSubscriber(const Broadcaster& b): Subscriber(b){Subscriber::attachMe();}
    void detachMe(){cout<<"lol"; Subscriber::detachMe(); }
}   

//main.cpp
int main(){
    Broadcaster b(); 
    LolSubscriber* s1 = new LolSubscriber (&b); //**You don't have to declare the subscriber as a pointer, but you need to pass a pointer into the Subscriber**
    b.update(1010101);      //update broadcaster. 
    s1 -> detachMe();   //**you can place this in its own destructor as well**
    delete s1; 
}

```
- A big improvement is using **std::weak_ptr**. Because:
  - You have no interest in managing each observer's lifetime
  - But you're interested in if they're still alive
 
 
### Builder
1. Motivation: so right now you want to produce a product (class Product), the product has many different features. Each feature is built by a builder(class Builder), but we need different types of 
builders, so there are (class ConcreteBuilder) under it. **It's suitable for one base class with many different implementations of the same method**

2. Core Mechanisms: **Polymorphism for having different builders, but same overall procedure.**

3. Example 
    ```cpp
    class Product{
    public: 
        Product(){}
    private: 
        std::vector<string> parts_;      //or you can have parts of different types. 
    }
    
    class Builder{      //an interface
    public: 
        Builder(){}
    private: 
        virtual void buildPartA() const = 0;    //need const because you don't want to modify anything in the class.   
        virtual void buildPartB() const = 0; 
        virtual void buildPartC() const = 0; 
    }   
    
    // You can have treehouse builder as well ;)
    class IglooBuilder:Builder{
    public:  
        ConcreteBuilder():Builder(){}
        ~ConcreteBuilder(){delete product_;}
        void buildPartA () override {product_ -> parts_.push_back("partA");}  
        void buildPartB () override {product_ -> parts_.push_back("partB");}  
        void buildPartC () override {product_ -> parts_.push_back("partC");}  
//override will make the compiler check if the base class has the exact signature.
// Also, we expect the builder to build a full product a certain type. Now it's type A
// The reason we have the base class Builder is the same sort of "workflow"
    private:
        void startNewProduct(){product_ = new Product(); }
        Product* getProduct(){Product* ret = product_; startNewProduct(); return ret;}  
        Product* product_; 
// Because the type of product will be different, we implement the getProduct function separately. 
    }
    
// Some people like to implement a Director class, but that's really optional
    
    //int main
    int main(){
        Builder* builder = new IglooBuilder(); 
        builder -> buildPartA(); 
        builder -> buildPartB(); 
        builder -> buildPartC();
        Product* product = builder -> getProduct();
        delete product; 
        delete builder; 
    }   
    ``` 

### Adapter
1. Motivation: it's like you have an Arduino serial, and one USB. You make an SerialToUSB adapter, such that **serial(adaptee). and USB(target) are standalone, but we have information flow: serial -> adapter -> USB, by having function calls USB -> adapter -> Serial**

2. **Polymorphism for the adapter tricking the target.**

3. Implementation
    ```cpp
        #include <string.h>     //memcpy
        class Serial_Adaptee{
        Public: 
            Serial_Adaptee(uint_8 data) : data_(data){} 
            uint_8 data_;     
        }
        
        //information source for USB_Target
        class USB_Source{
        public: 
            USB_Source(uint_16 data) : data_(data){}
            uint_16 emitData(){return data_;}
        private: 
            uint_16 data_; 
        }
    
        class USB_Target{
        public: 
            USB_Target(USB_Source* src) : src_(src), data_(0){}
            void transmitData(){data_ = src->emitData();}
        private: 
            const USB_Source* src_;  
            uint_16 data_;
        }
        
    //Adapter will "fool" the target by pretending to be its information source. 
        class Adapter : USB_Source{
        public: 
            Adapter(Serial_Adaptee& serial) : USB_Source(0), serial_(serial){}
            uint_16 emitData(){
                uint8 data = serial_.emitData(); 
                memcpy(data_, data, 1);     
                return data_;
            }
        private: 
            Serial_Adaptee& serial_; 
        } 
        
        
        int main(){
            Serial_Adaptee serial(100);
            Adapter adapter(serial);  
            USB_Target usb_target(&adapter);
            usb_target.transmit_data();  
        }
    ```

### State 

### Define your own type
```cpp
#ifdef COSTTYPE
#define COSTTYPE unsigned char
#endif
```

## Multi-threading ------------------------------------------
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

### Non-Virtual-Interface (NVI) (aka Template Method Pattern, template here means an "skeleton" structure)
- Widely used in STL!!
  ```cpp
  class shape{
  public: 
      int area(){
          if(stateIsValid()){throw std::logic_error("Not valid shape");}  //you have the same big workflow, but just one func is different
          return this -> calcArea(); 
      }
  private: 
      virtual calcArea();     // prefer to have virtual funcs private. Make it protected if child class needs to invoke the same thing. 
  }
  ```
	- Guidelines: 
		- use private virtual functions. 

#### Design Pattern
- Some applications might have a while loop in the loop in run in, **seems like it's blocking the thread**
	- a good pattern is: having start() separate from constructor, **So you this function may be put on a different thread, while you have the object sitting in the main thread**
	- **close() separate from destructor (close the sockets, but not destruct the object yet)**. so you the main thread can terminate the thread, while the thread is still joinable (else, the object will be destructed, and the thread will not be joinable.)
	```cpp
	class webserver{
		...
		void start(){app_.port(port_).multithreaded().run(); }
		//Stop the webserver
		void cleanup(){app_.stop(); }
		}
	int main(){
		util::Webserver ws();
		// So you can put start on a separate thread, while you still have control over it. 
		std::thread ws_th(&util::Webserver::start, &ws); 
		//DO STUFF
		// You also can terminate the thread. And the thread will be joinable
		ws.close(); 
		ws_th.join();
	}
	```

### Misc
- Semaphore - semaphore allows n number of threads to enter, while mutex can only allow one thread to enter.  

## Lambda Expression -----------------------------------------------
0. An anonymous function object (or functor).
1. Basic structure is
  ```cpp
  [capture](inputs)->return_type`{
      return something
  }
  //Capture is capturing a variable in the current scope (inside a vector is not a scope). capture a copy[=], a reference[&], a specific variable [var]
  // return type is optional.
  ```
  - An example is
    ```cpp
    auto get_point = [range_vec](unsigned int index)-> rigid2d::Vector2D {
      double theta = rigid2d::PI*2.0* static_cast<double>(index)/360.0;
      double range = range_vec[index];
      double x = range * sin(theta);
      double y = range * cos(theta);
      rigid2d::Vector2D point (x,y);
      return point;
    };          // you only get a functor here
    ```
  - capture by value:
    ```cpp
    double data;
    auto func = [=](int i){};     //default
    auto func = [data](){}
    ```
  - Capture by reference
    ```cpp
    [=, &i]{};      // OK: by-copy capture, except i is captured by reference
    ```

2. lambda expression can be used as predicate for std::find
    ```cpp
    auto search_result = std::find_if(this->open_list.begin(), this->open_list.end(),
            [&id](const A_star_node& node){return id == node.prm_vertex.id; });
    ```

3. **Lambda expression's return type is required when you have recursive calls within itself**.
  - You also need
  ```cpp
  #include <functional>
  std::function <bool (args)>
  ```
4. Lambda Expression Theory
  - In compilation, closure class is created from an lambda expression
  - In runtime, a closure object is created as an instance of closure class. It can be copied
  - **Empty parameter list () can be omitted, if there's no mutable, constexpr, noexcept, trailing types**
    ```cpp
    auto func = [vec]{return 1;};   //OK
    auto func = [vec]mutable{return 1;};    //wrong
    ```
  - **Mutable Lambdas: the closure by default, sets capture-by-copy params reference-to-const, i.e, they're not modifiable**
    - Because operator () inside the closure class is const, so the params are consts
    ```cpp
    std::vector<int> vec= {1,2,3};
    auto func = [vec]{vec[1]=1000;};      //Wrong, vec is automatically const
    auto func = [vec]()mutable{vec[1]=1000;};      //compiles
    ```
    - Code from the body will be transferred into the operator() function.
    - **Mutable Lambdas are "stateful" if you copy a lambda, i.e, the params are stored as a member variable, and change everytime we call it**
      ```cpp
      int x = 0;
      auto foo = [x] () mutable {
       /* "x" cannot be modified without keyword mutable. */
       x++; //OK
       return x;
      };
       // call foo
      std::cout << foo() << " ";    //get 1
      // assign foo to bar, they are both objects!!
      auto bar = foo;               //copied 1
      // call foo again
      std::cout << foo() << " ";    // get 2
      // call bar
      std::cout << bar() << " ";    //get 2
      ```
5. Move an object into a closure
  - In C++14, there's an easy way to do it
    - Because in C++11, you cannot capture the result of an expression, but in C++14 you can, it's now called "generalized lambda capture"
    ```cpp
      auto func = [pw = std::make_unique<Widget>()]{pw -> foo = 100; };    //OK, pw is a move-constructed copy
      auto func = [pw = std::move(widget_ptr)]{};    //OK
    ```
  - In C++11, you have to find substitutes
    1. Functor
      ```cpp
      class Functor{
        public:
          using Ptr = std::unique_ptr<Widget>;
          explicit Functor(Ptr&& ptr) : ptr_(std::move(ptr)){}    //you need std::move to transfer ownership
          bool operator() ()const{return true;}

        private:
          Ptr ptr_;
      };
      auto func = Functor(std::make_unique<Widget>());
      ```
    2. std::bind objects
      ```cpp
      std::vector<int> data;
      // 1. the second argument of std::bind is std::move
      // 2. Because internally, std::bind will create a copy of all arguments, and that object will be created using its move ctor
      // 3. That object is an lvalue inside std::bind, so use const std::vector<int>&, or std::vector<int>&
      auto func = std::bind([](const std::vector<int>& data){......}, std::move(data));
      ```
6. C++14 has "generic lambda" (I think this is the only place you can see auto as an argument)
  - Basics
    ```cpp
    auto some_func = [&](auto a, auto b){};     //valid
    auto some_func = [](auto a, int b){};       //params don't have to be all auto
    ```
    - Internally, some_func becomes
      ```cpp
      class CompilerGeneratedLambda{
        template<typename T, typename B>
        auto operator()(T a, B b) const{
          }
        // Don't forget the const, by default operator () of lambdas are const functions
      }
      ```

  - Universal reference
    ```cpp
    auto some_func1 = [](int&& x){};
    auto some_func2 = [](auto&& x){};
    int i = 1;
    some_func1(i);    //Error, needs rvalue reference
    some_func2(i);    //Fine
    ```
  - Variadic Params
    ```cpp
    // for auto&& and iny&&, many others
    auto some_func1 = [](auto&& ...args){
        return f(std::forward<decltype(args)>(args)...);
      };
    // for auto&& only
    auto some_func2 = [](auto&& ... args){
        return f(decltype(args)(args));     //?
      }
    ```
7. Lambda vs std::bind
  - Lambda is more concise (see [cautions in std::bind](./C++_design.md) )
    - For example, you need a lot of bind to make sure args were evaluated when they're called, not when they they're passed in.
  - You need type casting to disambiguate overloaded functions
  - Functions inside a Lambda is inlined in its closure class, while in ```std::bind```, they're function ptrs, which might be slower
  - **std::bind by default creates copies to params passed by it**

8. Cautions:
  - Pass by reference: You gotta make sure the reference will live longer than the closure
    ```cpp
      std::vector<std::function<int(int)>>;
      void addDivisor(){
        int divisor = 32;
        filters.emplace_back([&](int value){return value/divisor;});
      }   // Error: divisor lives shorter than the closure
    ```
    - **So make sure you use the closure right after the references**
    - Good practice: **write out all the references.**
      ```cpp
      std::all_of(vec.begin(), vec.end(), [](int i){return i > 0;});
      std::all_of(vec.begin(), vec.end(), [](const auto& i){return i > 0;})
      ```
  - Pass by value:
    1. You should not copy raw pointer, use a unique ptr. Otherwise, there might be double freeing/dangling ptr
    2. static/global variables are accessible to any lambdas
      - static/global variables are known during compile time, so their memory is known and won't change
      - pass by reference/copy means "to put the reference/copy into the function".
        - So there's no need to put a reference/copy to static/global variables
      - So pass by value is not immuned to accessing static variables
        ```cpp
        void addDivisor(){
            static int divisor
            std::vector<std::function<int(int)>> lambda_vec;
            lambda_vec.emplace_back(){
                [=](int value){return value/divisor;}
              }
            ++divisor;    // You think you've passed a copy of divisor? Wrong!
          }
        ```
    3. You cannot copy a member variable directly
      ```cpp
        class Foo{
          int divisor;
          void addDivisor(){
              std::vector<std::function<int(int)>> lambda_vec;
              lambda_vec.emplace_back(){
                  [divisor](int i){return value/divisor;}   //ERROR: divisor is not a local variable
                  [=](int i){return value/divisor;}   //This works, because = will copy this pointer, then divisor is implicitly
                  expanded as this -> divisor
                }
            }
        };
      ```
      - but even using = can possibly put a dangling pointer into the vector.
        ```cpp
            std::vector<std::function<int(int)>> lambda_vec;
            int main(){
              Foo* foo_ptr = new Foo();
              foo_ptr -> addDivisor();
              delete foo_ptr;
              //From now on, lambda_vec has dangling ptr in it!
            }
        ```
      - **The simplest and safest thing to do, is to make a copy of the member variable, then push it into the function**
        ```cpp
        std::vector<std::function<int(int)>> lambda_vec;
        void Foo::addDivisor(){
          auto divisor_copy = divisor;
          lambda_vec.emplace_back(
              [divisor_copy](int value){return value/divisor;}   //ERROR: divisor is not a local variable
            });       //C++11 way

          lambda_vec.emplace_back(
            [divisor = divisor](int value){return value/divisor}
          );
        }
        ```
  - Pass by value might be better than pass by reference
    - Scenario: two functions for lvalue, rvalue std::string are kinda redundant.
      - If they're inlined, that's fine, because inline functions are eventually **not actual function calls in machine code**
      - If they're not inlined, they will be two functions in object code, that'd be kinda redundant!!
    - Solution 1: universal reference
      ```cpp
      template <typename T>
      class Foo{
          void Bar(T&& b);      // here T should either be std::string&& or std::string&&
      }
      ```
      - Cons:
        1. **May stay only in header file because of the template**
        2. When you pass in a string literal, a temp obj will be created for std::string, then you move the temp obj, and finally you destroy it.
          - **So functions taking in universal reference will be more expensive with input args**
        3. Perfect forwarding can fail:
          1. Passing in bitfields, cuz bits cannot be referenced
            - On hardware level, ref and pointer are the samething.
          2. Passing in Templated function without casting its type.
          3. 0 or NULL as they will be deduced to int instead of ptr type
            - if type deduction fails, perfect fowarding fails.
          4. Braced Initializer
            - you can explicitly create such an object using auto
          5. Specific to ```std::string```
            - ```char 16_t[]``` cannot be directly converted to std::string
            - If ```char　16_t[]``` is passed in as an argument and perfect-forwarded to std::string, error msg is ugly
    - Solution 2: pass by value
      ```cpp
      Foo::Bar(std::string new_name);
      Bar(std::move(some_name));
      ```
      - Pros:
        1. new_name is completely independent
        2. You can use std::move for a name that's not used any more.
      - Cons:
        1. **One more move if we pass in ```std::move``` (but if this move is not expensive, we can totally use it!!)**
          - the cost is: move-construct temp obj, use it just as passing in lvalue ref and rvalue ref, finally destroy it
          - cost for lvalue ref, rvalue ref: 0.
        2. Consider this only for copyable objects. **Non-copyable objects will likely be movable only, which is better for rvalue-refeence + std::move**
      - Cautions:
        1. You construct object by 1. ctor, 2. assignemnt =
        2. ```std::string``` move assignment (like ```std::vector```) will steal the ptr to the underlying char[]
        3. copy ctor won't steal the ptr, instead it will copy chars.
           - the old char[] will be deallocated, if it's shorter than the new string.
        4. **This can add up, so by default DO NOT USE PASS BY VALUE**
        5. You might have some "slicing issues" with pass-by reference (no inheritance enabled)


## Pointers ------------------------------------------
### raw pointers
1. new and delete: new must be deleted, **otherwise there will be a memory leak!!**
  - new
    - new will call default initialization (if we don't have args ofc). 
  - new[]:**size must be provided as part of the signature** 
    - initialize an array using new: ```new int[10]();```
    ```new int[5] {1,2,3};  // without 5 wouldn't compile```
    - new[] must match delete[]. A simple delete will yield undefined behaviour. 
  - delete
    - delete should not be used on heap allocated objects
    - delete vs delete[]
      - delete will take not into account the number of objects, but delete[] will.   
      - delete[] should not be used on regular char*, unless it is ```char* c = new char[size_]; ```. 

2. struct that contains ptrs, and we create struct using new
    - ptr's default initialization is nullptr, so no memory allocation is done
    - so we need to call new to create that memory

3. Use Pointers
	- Initialization
    - ptr in class won't be initalized to null_ptr
      - **pointers do not get initialized automatically!! cuz you don't pay for what you don't need. So you need to initialize them to nullptr explicitly.**
		- Initialize this in the constructor body instead of initializer list!
	- sizeof(int*)/sizeof(int) generally gives you the size of the array, but on some IDEs, it doesn't. Be careful!
	- When to use raw pointers:
		- in small code where performance is crucial, and ownership has no confusion about it.  
		- If your function doesn't use the lifetime semantics of the smartpointer, use a raw pointer, or a reference. **You don't pay for what you don't need!**. 
			```cpp
				//good example: 
				void f(widget& w){use*(w); }
				//bad: 
				void f(shared_ptr<widget>& w){use (*w);}
				// because if another shared_ptr is also pointing to the same thing (which you don't know), and you do w.reset(new something ()), you do not modify 
				that pointer's object. 
			``` 
4. Drawbacks: ```int* i```
  - Array? 
  - Do you know if you should delete this? Ownership?
    - If yes, how? thru a dedicated destruction function, or delete?
      - If delete, is it delete[] or delete? 
  - Dangling pointer? 
  - missing one of the poitner's occurances?

5. ```std::nothrow```: **disable exceptions during new or new[]**, and get nullptr for return instead. 
    ```cpp
    #include <new>
    while(1){
        int *ptr = new (std::nothrow) int[100000000ul]; // This will fail
        if (ptr == nullptr) cout<<"failed to allocate memory"<<endl;    
    }
    ```

6. placement new
    1. uses:
        - **Placement new allows us to allocate memory on stack, but you can use heap too!**
        - when memory is limited, there might be memory failure on heap.
        - Easier memory management (don't need to free that memory yourself)
        - Faster pointer memory construction
    2.  example
        ```cpp
        #include <iostream>
        #include <string>
        using namespace std;
        int main()
        {
            //example 1
            char *buf  = new char[sizeof(string)]; // pre-allocated buffer
            string *p = new (buf) string("hi");    // placement new, takes less time to construct
            string *q = new string("hi");          // ordinary heap allocation

            // Example 2
            while(1){
                int *ptr = new (std::nothrow) int[100000000ul]; // This will fail silently
                char alt_arr[100000000ul * sizeof(int)];
                int* ptr2 = new(alt_arr) int(5);      //put a single 5 in the slot
            }
            return 0;
        }
        ```
    3. Peligros: placement new will yield segfault: the pointer passed in is
        1. void pointer
        2. nullptr
        3. not pointing to anything

### C++ Pointers (C++11)
### Smart Pointers
- Motivation: a scoping object that can hold RAII object, where resources are allocated on heap. C++ is not a garbage collecting language, this is important. 
	- raw pointers are encapuslated by a smart pointer, so the smart pointer is responsible for the raw pointer. 
	- **The purpose of smart ptrs is to prevent memory leaks, and to gurantee the liveliness of an object pointed to by multiple pointers. Also, we do not need to explicit delete a smart ptr.**

- Short Summary: 
  - auto_ptr is C++ 98's unique_ptr
  - const shared_ptr is equivalent to T*const, where p itself is const, not the pointee
    - must be initialized in initializer_list!

### Unique Pointer
- Motivation
	- Ownership can be only one. Can be moved to another object, but not by copying
	- std::unique_pointer is smaller and more efficient than boost::scoped_ptr. The size is only one raw pointer
	- supports rvalue. 
- Basics
  - **Same size as a raw pointer**
  - Internally has a pointer pointing to heap memory, then delete it using delete.
  - destruct the object by ```reset()```
  - return ptr and gives up ownership: ```release()```
- Examples 
	1. declaration
		```
		#include<memory>
    // 1. make unique
		std::unique_ptr<LargeObject> pLarge = make_unique<LargeObject> ();

		// 2. create using reset. 
		std::unique_ptr<LargeObject> ptr; 
		ptr.reset(new LargeObject()); 

    // 3. very convenient!
    using Ptr = std::unique_ptr<int>;
    auto i = new int(1);
    Ptr ptr(i);

		// 4. Not recommended, since it's not exception safe. 
    std::unique_ptr<LargeObject> pNewLarge(new LargeObject()); 

    //NOT WORK: IMPLICIT CONVERSION RAW POINTER -> SMART POINTER might cause problems. 
    unique_ptr = some_ptr;    // not working, have to use reset.   
		```
		- In a class, You can initialize a unique pointer like
		```
			Foo(int &i):j(new int(i)){          }
			//But you can't do 
			j = new int(i); 
		```
	2. Get the raw pointer ```pLarge.get();```
	3. delete the object pointed to ```pLarge.reset() ```
	4. change ownership ```pNewLarge = std::move(pLarge)       //now pLarge is nullptr.```
	5. get raw pointer ```ptr.get();```
	6. Make_unique
		- make_unique can is doing std::forward() on args, for non-array type.
		- For array types, you should specify size (TODO)
		- Make_unique uses template, whose type will be deduced. however, if you use initializer list, it won't be deduced 
			```cpp
			std::make_unique<std::vector<int>>({1,2,3});		//Bad: Initializer list will not be deduced
			std::make_unique<std::vector<int>>(std::vector<int>{1,2,3});		//Good: Initializer list will not be deduced
			```
  7. Ease to convert to shared_ptr:   //thru move semantics, or copy elision
    ```cpp
      std::unique_ptr<int> arr_ptr (new int{1});
      std::shared_ptr<int> ptr2 = std::move(arr_ptr);
    ```
    - **This can be useful in Factory method, as the factory function can allow the pointer being used either as unique_ptr, or shared_ptr in the future**
    - Can be converted to ```std::shared_ptr<void>```
      ```cpp
      std::unique_ptr<int> u_ptr (new int{1}); 
      std::shared_ptr<void> ptr = u_ptr; 
      ```

  8. **Clearly distinguish pointer to a single obj, or to an array**
    ```
      std::unique_ptr<int[]> arr_ptr (new int[10] {1,2,3});
      cout<<arr_ptr[2];
    ```

- Uses 
  - Typical use is factory method. 
    ```cpp
     class Investment; 
     class Stocks: public Investment; 
     class Bonds: public Investment; 
     template <typename T>
     std::unique_ptr<Investment> makeInvestment(T&& args);    //Factory function that returns a ptr to investment, on demand
    ```
  - Pass unique pointer into function
    - Transfer ownership, by std::move (for lvalues) or rvalues
    ```C++
    void Foo(std::unique_ptr<Bar> bar_ptr); 
    Foo(std::unique_ptr<Bar>(new Bar())); 
    //OR
    std::unique_ptr<Bar> bar_ptr_(new Bar());
    Foo(std::move(bar_ptr_));	//move semantics for lvalues. 
    ```
  - Passing it out of a function
    - Transfer ownership only when the pointer is of a different type. (this is called "copy elision')
    ```
      class Base{...}; 
      class derived{...}; 
      std::unique_ptr<Base> Func(std::unique_ptr<Base> base){
        return base;	//transferring ownership, because otherwise base will be destroyed
        return std::unique_ptr<Base>(new Base());	//rvalue, fair enough
        std::unique_ptr<Derived> derived_ptr(new Derived()); 
        return std::move(derived);		//move for different type 
        return raw_ptr;//no ownership transferring
        }
    ```
  - ref to object created by unique_ptr, what if unique_ptr is nullptr? How to check the reference? using ```&```.
    ```c++
    #include <memory>
    #include <iostream>
    using std::cout;
    using std::endl;

    void foo(int & i){
        if (&i == nullptr) cout<<"ha"<<endl;
        else cout<<"he"<<endl;
    }
    int main(){
        std::unique_ptr<int> i;
        foo(*i);
    }
    ```

- Advanced Uses
  - C++ unique_ptr signature allows a custom deleter (second template argument): 
    ```cpp
      template<class T, class Deleter=std::default_delete<T>>
      class unique_ptr; 

      //So a unique_ptr is actually: 
      | raw_ptr | deleter |
    ```
  - Custom Deleter: a custom deleter could be a **functor**, a **lambda**, or a **function pointer**
    ```cpp
      struct CustomDeleter{
          void operator()(Obj* obj)const{     //Define a functor here. 
              cout<<"HAHAHA"<<endl; 
              delete obj; 
            }
        }

      int main(){
        Obj* obj_ptr = nullptr; // or some function that returns a raw pointer
        
        // Method 1: empty (no-data members) functor: 
        auto rp = std::unique_ptr<Obj, CustomDeleter>(obj_ptr, CustomDeleter());     // This is how we embed a custom deleter

        // Method 2: capture-less lambda, also smallest implementation      //THIS IS THE PREFERRED WAY TO CREATE A custom deleter 
        auto lam = [](Obj* p){ delete p; };   
        auto rp2 = std::unique_ptr<Obj, decltype(lam)>(obj_ptr, lam);     // you need decltype, as we need the TYPE of the lambda

        // Method 3: function pointer, 16 bytes for that. slightly larger
        void func(obj*); 
        std::unique_ptr<Obj, void(*)(int*)>;    //or decltype(&func)

        // Method 4: std::function, which is MUCH LARGER
        std::unique_ptr<obj, std::function<void(int*)>>; 
        }
    ```
    - After you embed the custom deleter, you can use the unique_ptr as usual: 
      ```cpp
        rp.reset(some_obj_ptr); 
        ...
      ```

- Cautions
  - Except for copy elision, we cannot copy a unique_ptr, because of ```unique_ptr(const unique_ptr&) = delete;```
  - use unique_ptr reference? 
    - If you have lambda expression like ```[&](){ptr...}```, sure go for it. 
    - don't use pointer to a smart pointer. That totally loses its purpose. 
    - don't use reference to smart pointer either. Bad. 
  - unique_ptr is meant to replace new, delete. 
    - so it doesn't work with ptrs to stack allocated objects. 

### Shared_pointer
- Motivation
	- ownership can be multiple. The raw pointer won't be freed until the last owner is out of scope. 
- Basics
	1. make shared pointers
		```cpp
		#include <memory>
		std::shared_ptr<LargeObject> pLarge = make_shared<LargeObject>();  
		//not recommend std::shared_ptr<LargeObject> pLarge(new LargeObject)，since it's slower and not exception safe. Because you first allocate memory for the control block, then allocate 
		memory for the object. If you do make_shared, you will allocate the two in one call, which reduces construction overhead. 
		//Or, in a class, 
		std::shared_ptr<LargeObject>pLarge(nullptr);      
		```
	2. Count references ```pLarge.use_count();```
	3. get the raw pointer ```pLarge.get();```
	4. frees the object pointed to by the pointer, delete a pointer. 
		```cpp
		pLarge.reset(); //sets the pointer to null, minus the reference count by 1.  
		pLarge = nullptr;   //sets the pointer to null. 
		pLarge = make_shared<LargeObject>();    //frees the object, and point to a new object. 
		```
	5. create shared_ptr from other shared_ptr, 
		```cpp
		auto pNewLarge(pLarge); 
		pNewLarge = pLarge; 
		//or 
		std::shared_ptr<LargeObject> pLarge(nullptr); 
		pNewLarge.swap(pLarge);          

- Uses
  - ```std::shared_ptr<void>``` can be used as a replacement for void*, which can store any type of raw pointer, or unique_ptr!!!
    ```cpp
      std::shared_ptr<void> ptr (new Foo());          //creating a new Foo ptr
      ptr.get();        // return a std::shared_ptr<void>
      *(std::static_pointer_cast<int>(ptr));        //This is how you use it, Note that we're using std::static_pointer_cast
    ```
    - **ptr can call Foo type deleter, which means we don't need to worry about deletion! YAYYY** even tho ptr itself is ```void```
      - Cuz ptr stores a custom deleter during initialization. Whether the actual type is a child class, or in this case Foo, their default deleter is passed in here. 
      - Therefore, even tho .get() will return a ```shared_ptr<void>```, the actual deleter is the default
  - **shared_ptr = nullptr**, you can do this 

- Cautions: 
  - **shared_ptr cannot be converted back to unique_ptr**
  - **shared_ptr doesn't work with C arrays, use std::vector instead**
    - there's no ```std::shared_ptr<T[]>``` like unique_ptr does
    - no []. so use ptr arithmatic on shared_ptr
  - **Never pass a raw pointer into shared_ptr**: 
    - The raw ptr might be owned by multiple shared_ptr.
      - So only the first one destructing it can delete it successfully. Otherones will give undefined errors. 
      - only time when you have to use a raw ptr is when you have custom deleter. Then, use new
	- **if you pass "this" pointer to an external shared_ptr, be careful** 
    ```cpp
    class Foo{
      static void processFoo(std::vector<std::unique_ptr<Foo>> processed&){
          ...
          processed.push_back(this);  // Here this is implicitly converted into a new std::shared_ptr, whose control block 
          //has nothing to do with this object
          //So the external processed vector might delete this object AFTER it gets destructed
        }
      }
    ```
    - So you can use ```std::enable_shared_from_this``` to address **this specific issue**
      - ```std::enable_shared_from_this``` is called a "base class template"
      - Internally, enable_shared_from_this will share the same control block with **an existing shared_pointer** 
      - So, you need to make sure **at least one shared_ptr has been created**
        - This could be done by Factory method
      ```cpp
        class Foo : public std::enable_shared_from_this<Foo>{
          public: 
            Foo& createFoo(); 
            static void processFoo(std::vector<std::unique_ptr<Foo>> processed&){
                processed.emplace_back(shared_from_this());       // Built in enable_shared_from_this function
              }; 
          private: 
            //ctors
        }
      ```

#### Theory
- shared_ptr is more flexible as **it doesn't require custom deleter as part of its type**.
  ```cpp
    #include <memory>
    auto customDeleter1 = [](Foo* f){delete f}; 
    auto customDeleter2 = [](Foo* f){delete f}; 
    std::shared_ptr<Foo> ptr1 (new Foo, customDeleter1); 
    std::shared_ptr<Foo> ptr2 (new Foo, customDeleter2); 

    //This allows you to put these in a more generic vector: 
    std::vector< std::shared_ptr<Foo> >{ptr1, ptr2}; 
  ```
- **size is two pointers, one is for the raw pointer, one is for the ptr control block.** 
  - shared_ptr also has a virtual function that makes sure the right derived class is deleted  
  - control block: a reference counter: a copy of custom deleter, and a copy of an allocator. 
    - constructed when a **new object** is created
  - One key thing about shared_ptr is reference count: stored in heap memory (i.e control block of the object, see below), incrememented only by copy operations. 
    - Ref won't increment the ref count: 
      - move assignment / construction
    - Things will change ref count: 
      - using a raw ptr  
      - from another shared_ptr
    - Things will create a ref count (as well as a control block)
      - make_shared(creating a new object)
      - unique_ptr  
    - Ref must be changed atomically, so shared_ptr is a bit slower. 
  
  ![](error_pics/control_block.png)

- **Prefer std::make_shared to new**
  - std::make_shared perfect forward arguments to the object's dynamic constructor
  - **Advantage 1:** in make_shared, new and ptr storage happens atomically, while in new, they're two separate steps
    ```cpp
    processFoo(std::make_shared<Foo>(), some_small_func());  // here the shared_ptr creates memory and stores the raw ptr atomically
    processFoo(std::shared_ptr<Foo> (new spw), some_small_func());  // here some_small_func is computed between creating the new pointer, and storing it with the shared_ptr!    
    // This creates potential memory leak, if some_small_func may fail. 
    ```
    - This is because the compiler doesn't generate code to make sure about that order. 
    - So, if you have to use new, you must be doing custom deletion.
      ```cpp
        std::shared_ptr<Foo> ptr (new, customDelete); 
        processFoo(ptr, some_small_func); 
      ```
  - **Advantage 2:** make_shared has the memory and the control block in the same place,  so one memory call is fine, which decreases the static size of the program
    - Speed might be faster as we allocate memory only once
  - **Disadvange 1:** cannot have custom deleter
    - Do not take in braces (we've seen that, because make_shared takes in template argument, and {} is not type deducible)
      ```cpp
        std::make_shared<std::vector<int>>({1,2,3});    //illegal
      ```
    - **Disadvange 2:** might have a delay between the destruction of ```shared_ptr ``` destruction of object
      - This is because the memory block, for the control block and the object, are stored together. 
      - So the memory it occupies cannot be released, just because the object is destructed, 
        - That's because: weak pointer might also be pointing to the obj. 
        - Weak count will count how many weak_ptrs there are, but weak count will use the primary count. 
      - 

### Weak_pointer
- Motivation: 
  - Can access an object owned by shared_ptrs. **serving as an augmentation of shared_ptr**
  - But this does not participate in ownership, so **no lifetime managing**, hence nothing interferes with a reference count. 
objects.
- Basics
  - no guarantee the referenced object is still alive. (Dangling pointer)
    - But you can check it, by **reading the exising shared_ptr's weak reference!!!**
  - created by shared_ptr
  - Can return a shared_ptr, or null (if  the pointee is not alive)
  - Cannot be dereferenced directly
  - E.g
    ```cpp
      std::shared_ptr<Foo> ptr1 = std::make_shared<Foo>(args); 
      std::weak_ptr<Foo> ptr2(ptr);     //create like this.

      //checking liveliness of the pointee, only
      if (ptr2.expired())

      // Checks the liveliness and Return a shared_ptr ATOMICALLY
      std::shared_ptr<Foo> ptr3 = ptr.lock(); 

      // Returns a shared_ptr and throws a std::bad_weak_ptr error: 
      std::shared_ptr<Foo> ptr4(ptr2);  

    ```
- use 
  - This can be used to break the circular reference between two shared_ptr
    ```cpp
      class Foo{
        std::shared_ptr<Bar> ptr; 
      }
      
      class Bar{
          //Option 1
          std::shared_ptr<Foo> ptr;     //this is circular, neither object will be deleted; 
          // Option 2
          Foo* ptr_2;       // This doens't tell you the liveliness of Foo
          std::weak_ptr<Foo> ptr_3;     // This will not try to delete A, so won't cause circular issue. 
        }
    ```
  - Applications where you don't want to manage the livetime of tthe obeject, but you do care about their liveliness, such as**Cache or the observer pattern** 
  ```cpp
    #include <memory>
    std::shared_ptr<Foo> returnCachedPtr(id){
        auto obj_ptr = cache[id].lcok();    // here cache can be std::unordered_map. 
        if (obj_ptr != nullptr){
            obj_ptr = load_Object(); 
          }
        return obj_ptr; 
      }
  ```

### Related tools
#### std::function vs function pointer
- Motivation
  - std::function can store any "callable objects", (class with overloaded(), lambda,etc.), aims to replace function pointer.
- Use of std::function
  - std::function(void(output)) is common practice
  - std::function can be used as a left value
    ```C++
      #include <functional>
        int func (int) {} 
        class Bar{public: int operator()(int a){return a; }};//this is a functor
      int main()
      {
        Bar bar; 
        std::function<int(int)> foo = func;  
        foo = bar;
      }
    ```

- std::function can be used to represent static, non static functions, after binding. 
  ```C++
    int(int) func; 
    class Lol{
      static int (int a) static_lol; 
      int (int a) non_static_lol; 
    }

    int main(){
      std::function<int(int)> foo1 = func
      std::function(int<int>) foo3 = Lol::static_lol; 
      Lol lol; 
      std::function<int(int)> foo2 = std::bind(&Lol::non_static_lol, &lol, std::placeholders::_1);

      func1(1)
    }
  ```
- Drawback of ```std::function```
  - throws an exception. 
  - std::function is slower, and takes up more space, because it the object itself takes up fixed amount of memory on stack. If memory is not enough, it will go to heap

- Function pointer
  - function pointer is 16 bytes, while a regular pointer is only 8 bytes. 
  - Function pointer **points to data, not to code**, so we don't need to free that memory
  - **Return type of a function pointer should have \***
    - Also, if we remove (), it will become a function that returns void*. 
    ```cpp
      void (*func_ptr)(double) = &some_void_func;
      void (*func_ptr)(double) = some_void_func;    //the function name = the function's address
    ```
  - **There's also a simpler version of function pointer**
    ```cpp
      int pf(int);
    ```
  - Invoking a function thru function pointer: 
    ```cpp
      (*func_ptr)(10); 
      func_ptr(10); //the function name = the function's address
    ```
  - Usage:

- pointer to member function vs functor vs std::function: 
  ```cpp
    class Foo{
      bool f1(int i); 
      }
    int main(){
      bool (Foo:*mfn)(int); 
      mfn = &Foo:f1;    //in c++, member functions belong to the class, not a specific object. 
      Foo foo; 
      (foo.*mfn)(11);   //Pay attention to the syntax here!!
      }
  ```
  - Equivalently, you can have a functor: 
    ```cpp
    struct Foo {
      void display_greeting() {
          std::cout << "Hello, world.\n";
      }
  };

    int main() {
        Foo f;
        auto greet = std::mem_fn(&Foo::display_greeting);
        greet(f);
    }
    ```
  - Cons: you have to know the exact type of the object. If the object type is different, even if your function is of the same type, you're done. 
  - USE an std::function instead
    ```cpp
    using function_type = std::function<double(int, float, double)>;
    std::vector<function_type> bindings;

    // var #1 - you can use simple function
    function_type var1 = foo_fn;
    bindings.push_back(var1);
    
    // var #2 - you can use member function 
    function_type var2 = std::bind(&foo_struct::foo_fn, fs, _1, _2, _3);
    bindings.push_back(var2);
    ```
    - Cons: Big, and **requires the object to be copy constructable (so if it's in unique_ptr, it won't work)**

#### std::bind 
- generate a function object
  - succeeds std::bind1st, std::bind2nd
- **IF you can use lambda, don't use std::bind**
- **bind can be used on: function object, a pointer to function, or even a pointer to member**, and will return an object of the same type. 
  ```C++
  #include <functional>
    int func1(int){} 

    class Lol{
    public:
        int l; 
        void non_static_lol(int i){cout<<i<<endl;}; 
    };
      
      
    int main()
    {
        //bind to function object
      std::bind(func1, std::placeholders::_1);

    // bind to a member function
      Lol lol; 
      auto func2 = std::bind(&Lol::non_static_lol, &lol, std::placeholders::_1);	//Note that the first parameter should be an object for the class, so you get x.non_static_lol(); ALSO IMPORTANT: don't use object->func for bind!!
      func2(4);		
    }
  ```
  - ```std::bind(&func, 1)``` always passes 1 into the function. 
  - std::placeholders::_1, _2 ..., these are the Nth argument. 
- Nice Usage
  - passes in func1 as an argument for Foo, and func1 doesn't have to be evaluated when being passed in, but when Foo is invoked
    ```cpp
    Foo(int); 
    int func1(return CurrentTime);  //currenttime in seconds
    //without std::bind
    Foo(func1());   //CurrentTime is evaluated when being passed in

    //std::bind
    auto Foo_bound = std::bind(Foo, std::bind(func1));   //You put func1 there, but not evaluated yet. 
    Foo_bound();        // now currenttime is being passed in. 
    ```
- Cautions
  - **Internally, std::bind will create a copy of all arguments. Therefore, move/copy ctor might be invoked** 
      ```cpp
      Foo f; 
      int i = 3; 
      std::bind(func1, std::move(i));     // move ctor is used inside std::bind to create a copy of the param
      std::bind(func1, i);     // copy ctor is used internally
      ```
  - **VERY IMPORTANT, you should use std::ref to bind the function from the same object, otherwise, copy ctor is called by std::bind!!!**. std::ref is also in <functional>. By default, std::bind has const operator() for its params
    ```cpp
      std::bind(&Foo::func, std::ref(obj));
    ```
   - **You need type casting to disambiguate overloaded functions** 
      ```cpp
      void Foo(Time t); 
      void Foo(Time t, double i); 
      auto Bar = std::bind(Foo, std::bind(std::plus<>(), std::chrono::steady_clock::now(), 1h), std::placeholders::_1);     // ERROR: std::bind doesn't resolve overloaded functions, so there's ambiguity here
      auto Bar = std::bind(static_cast<void(*)(Time, double)>(Foo), std::bind(std::plus<>(), std::chrono::steady_clock::now(), 1h), std::placeholders::_1);     // std::bind doesn't resolve overloaded functions, so there's ambiguity here
      ```
  - std::bind internally has a function pointer that calls the bound function, which might be slower than lambda (inline function)
    ```cpp
    Bar(123.4);      // calls the function to Foo 
    // Lambda
    auto Bar_lambda = [](double i){Foo(i);};    //Foo is inline, which is faster
    ```
      



### Small Design Choices
1. same interface functions like tf2::toMsg(Intype i) in ROS 
	- you might have function overloading for functions with the same arguments. Therefore, they do tf2::toMsg(Intype i Outtype o); 
2. Callback
	- widely used in server-side programming
	- can be used to store **any callable object**: something that can be called as a function.
		- A C fucntion pointer
		- A Lambda Expression
		- A functor (an object with overloaded())
3. **managing thread & object: easy to check and terminate!** 
  ```cpp
  using obj_thread = std::pair<obj*, (std::thread)*>
  obj_thread* getObjThread{
      obj* obj_ptr = new obj();   //since we're using new, the object won't be destroyed by stack
     return new obj_thread(obj_ptr, new std::thread(obj::func, obj_ptr)); 
    }
  int main(){
      ...
    threads.emplace_back(getObjThread()); 

    for(auto i = std::begin(threads); i != std::end(threads); ++i){
        if (((*i) -> first) -> stillValid()) do_stuff(); 
        else{
            (*i) -> second -> join(); 
            threads_.erase(i++); 
          }
      } 
    }
  ```
4. **Return unique_ptr from a function** 
  ```cpp
    using connection_ptr = std::unique_ptr<some_connection>; 
    connection_ptr makeConnection(){
        return std::make_unique<some_connection>();   
        // C++14 introduces make_unique; 
        // all make_unique is to 1. call new operator with args 2. makes exception-safety (returns null insteadof throwing exceptions)
        //the caller will move_construct from the returned unique_ptr. Therefore the object in this scope will be extended to the caller. 
        //Technically, unique_ptr cannot be copied. But here, since we're returning an rvalue of unique_ptr, "copy elision" allows the caller to move construct it. 
      }
  ```
  - Note: rvalue is required if we're trying to create a std::pair, std::tuple with unique_ptrs
    - If you construct unique_ptr right on the fly, **copy elision** allows you to do it
    - If you already constructed unique_ptr, then you need to std::move it. 
      ```cpp
        vector<unique_ptr<int>> songs;
        songs.push_back(make_unique<int>(1));     //copy-elision
        auto song = make_unique<int>(2);  
      //   songs.push_back(song);     //Error: Now you have to std::move
        songs.push_back(std::move(song));     //Now you have to std::move
      ```
5. Handle Design Pattern
  ```cpp
    class some_connection{
        void Handle(){
            while (1){
                ...
                if (!some_flag_) break; 
              }
          }
      }; 

    using connection_ptr = std::unique_ptr<some_connection>; 
    using connection_thread_ptr = std::unique_ptr<connection_thread>; 
    Factory(){
      connection_ptr connection = std::make_unique<some_connection>(...); 
      return std::make_unique<connection_thread>(std::move(connection), std::thread(&some_connection::Handle, connection.get()))
    }
  ```

