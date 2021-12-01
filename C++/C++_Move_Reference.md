
## Move_semantics & Reference 
- **Remember, if you have clearly declared something, you get what you declare.** if you can get the address of a variable, then the reference to it is an l-value reference. 
  - int&& a = 10;  is an r-value
	- auto&& b = a;  this is a l-value reference, because you can get the address of a. But auto&& could be used on rvalue reference

- Short Summary	
    - std::move and std::forward both don't do anything in runtime. 
    - **Perform std::move, std::forward on variable when it's last used.**
    - **Move ctor** takes in rvalues, and we need to bind an rvalue_reference to an r-value. The rvalue_reference object is an lvalue itself, so we need ```std::forward```
        ```cpp
        using std::unique_ptr<int> = Ptr; 
        void(Ptr&&){
            Ptr q = std::make_unique<int>(4); 
            q = p;  // Error, need std::forward<int>
        }
        ```
  

### Reference
1. reference collapsing: (C++98, 03). There are two types: 
   - rvalue ref to rvalue -> rvalue: int&& &&
   - others, e.g, ```A& & -> A& (if A)``` (as long as there's lvalue reference, you will get lvalue reference)
   - Key mechanism: 
       - **explicit reference to reference is not allowed**, but compiler can use it when deducing types
           ```cpp
            int x = 3;
            auto& & rx = x;   // error
           ``` 
    - Refence Collapsing happens in 4 places: 
        1. template
        2. auto 
            ```cpp
            auto&& k = x;     // if x could be int&, or int&&
            ```
        3. typedef or alias (using)
            ```cpp
            template <typename T>
            class Widget{
                public: 
                  typedef T&& Universal_Ref;    // T could be int&, or int&&
              }
            ```
        4.decltype 

## Rvalue, Xvalue, Glvalue, PRvalue
1. Overview: 
    1. glvalue (generalized l value), prvalue: pure-rvalue, like literals. Xvalue (将亡值) 
        https://www.youtube.com/watch?v=tYJa34ntXXA    
    2. Expression Category: rvalue, lvalue. Value Category: r-value reference, etc, they are types. 
    3. glvalue = xvalue + lvalue, rvalue = prvalue + xvalue

2. Rvalue-reference - c++11. 
    - rvalue value cannot be assigned to an lvalue
     ```cpp
      void foo(int&& T){++T; }
      viud bar(const int&& T){++T; }
      int i = 0; 
      foo(i);     //i becomes 1; 
      bar(i);     //error: this would bind an rvalue reference to an lvalue
     ```
     - Scalar is never const rvalue
      ```cpp
      7;    // This is int&&, not const int&&
      ```
    - no object is of "lvalue" or "rvalue" (i.e,t no value-category)
        - there're lvalue expressions, rvalue expressions.
          - expression can be: operatori and operand, constants, literals
          - There are rvalue references, but no rvalue objects
          - reference is just an alias. 
        - int&& rrx = 2
          - a temporary object of int is created, but its lifetime is extended to the lifetime of rrx. 
          - expression rrx is an lvalue, as we can take its address and get the address of the tmp object. At the same time, it's rvalue reference. 
          - we can modify the value of the temp object, through rrx = 4; 
        - ```const int& crx = 2```
          - expression crx is an lvalue reference

3. Xvalue - reference 
    1. 将亡值，usually from move. 
    2. They are valid objects until ```;```. If they're not POD, you can treat them as: 
        ```cpp
        struct Foo{}; 
        Foo foo(){
            return Foo(); 
        }
        Foo f; 
        foo() = f; // use default Foo& Foo(const Foo&), which returns an xvalue in this case. Treat it as a valid object until termination.
        ```

4. unversal reference
    1. Anything type that needs to be deduced, by template T or by auto. **The foundation of universal reference, is type deduction in a reference-collapsing context.** 
    2. Universal reference is built upon reference collapsing. 
    3. This does not mean any template function T can have T&& as a universal reference. 
    4. The confusing point is: **a named variable itself is always an lvalue. But it can have the type of rvalue-reference.** 
        ```cpp
        // example 1
        Widget&& var1 = makeWidget(); //makeWidget returns an rvalue to var1, but var 1 itself is lvalue, since it's a named variable! 
        // example 2
        template<typename T>
        class Widget {
          Widget(Widget&& rhs);        // rhs’s type is rvalue reference,
           ...                          // but rhs itself is an lvalue
        };
        ```
    so to truly get transform these named variables to rvalue, we need perfect forwarding.  

5. **Distinguishing unversal reference and rvalue reference**
  - ```void foo(Widget&& param)``` is no doubt an rvalue,
  - This is also apparently rvalue
    ```cpp
    template <typename T>
    void f(std::vector<T>&& param){}  // type deduction will not determine universal referenceness
    ```
  - std::vector push_back vs emplace_back: 
    ```cpp
    //So push_back will push Widget&& reference.
    template <class T ..>
    class vector{
        public: 
        void push_back(T&& x){}     //std::vector<int> will pass int as T, so this is rvalue. 
        void push_back( const T& value );   

        template <class ... Args>
        void emplace_back(Args&& ...args);      // This is truly a universal reference
      }

    std::vector<int> v; 
    v.emplace_back(12);       // So 12 will be deduced to rvalue. 
    v.emplace_back<double>(12.5);     // This is an edge case, will push 12 to the vec
    v.push_back(12);        // this is an rvalue, no doubt
    ```
- const T&&?? not universal reference? constness? 
  - **Universal referenceness is built on top of type deduction**
    ```cpp
      template <typename T>
      void f(T&& param); 

      template <typename T>
      void f(const T&& param);    // Even const will make T&& an rvalue!
    ```
  - E.g, find the mistake in the above code
    ```cpp
    #include <utility>
    void foo(int&&){}
    int main()
    {
        const int&& j = 7;        //const int&& is that rvalue?
        foo(std::forward<const int>(j));
        return 0;
    }
    ```
    - const rvalue reference ```const in&&``` is not recommended, as we think we should always be able to change it. 
    - we are passing in const int&& as int&& into foo(int&&), which is not allowed. 

5. Misc
	- ```const char(&a)[5]``` is an array of 5 char references
	- If you pass a rvalue into a const lvalue reference: 
		- lvalue extends the rvalue reference lifetime to the end of function, 
		- but even if you've stored the value in another var, the other var cannot live after the function. 						

6. reference qualifier for member class. This can be combined with function that returns rvalue. 
	```cpp
		class Foo{
			public:
				Foo() = default;		//default constructor won't be generated automatically
				Foo(Foo&& ){cout<<"Foo move ctor"<<endl; }		//move constructor for constructing using a r-value 
				Foo(const Foo&) {cout<<"Foo Copy ctor"<<endl; } //move ctor by default will delete the copy ctor 
				Foo& operator=(const Foo&){cout<<"Foo operator = "<<endl;}	//move ctor deletes operator = 
			void func() & {cout<<"this pointer is lvalue ";};
			void func() && {cout<<"this pointer is rvalue ";};
			const int num = 4;
		};

		class Bar{
				public: 
						Bar(){}
						Bar(const Bar& b){
								cout<<"bar copy constructor"<<endl; 
								foo = b.foo; }
						Foo& getFoo()& {cout<<"lvalue foo is returned "<<endl; return foo;}	//foo is already lvalue
						Foo&& getFoo()&& {cout<<"rvalue foo is returned "<<endl; return std::move(foo);}	//This is key to using move constructor: once the Bar object is rvalue, you return an rvalue of foo. if return type is Foo, then the lvalue will be returned; also you need to use std::move(foo);
				private:
						Foo foo; 
		}; 

		int main(){
				Bar bar;
				auto r_foo = Bar().getFoo();		//auto is KEY, it will be dereferenced to Foo&&, and r_foo will
		}
	```
  - **if not marked with &&, a function can be accessed by both rvalue, or lvalue**

### Perfect Forwarding
1. motivation: to allow the user to call a function, as if directly (which means
preserving rvalue reference or lvalue reference)
i.e, **if a lvalue universal reference is bound to a lvalue, then this variable -> rvalue**
    - Perfect forwarding is actually forwarding the reference, cv qualifiers. 

2. Use case: a single use case, **To cast a TEMPLATED param as either lvalue, or rvalue.**
    ```cpp
    template<typename T>
    class Widget {
        Widget(T&& rhs){
            std::forward<T>(rhs) -> ... 
        }        // rhs’s type is rvalue reference, but rhs itself is an lvalue
    };
    ```
    - Ok so T&& is called universal reference param. 
    - T will be resolved to know if it's an rvalue or lvalue?

3. **it's different from std::move, as move will simply cast a left value to right value.**

4. ```std::forward``` will only cast, if the reference is initialized as rvalue. Therefore, we still need std::move for casting lvalue reference -> rvalue reference

5. Cautions: perfect forwarding cannot be used on everything:
    - **Perfect forwarding is built on top of type deduction. If type deduction fails, perfect forwarding fails** 
    - Say we have this perfect-forwarding setup
      ```cpp
      template <typename T>
      void f(T&& param){
          foo(std::forward<T> param); 
      }
      ```
    - Braced initializers: 
      ```cpp
      void f(const std::vector<T>& v);
      void foo(const std::vector<T>& v);
      f({1}); 
      ```
      - {} does not get type-deducted for templated functions.  
      - But {} gets deduced in auto. So you can use it as a fix
        ```cpp
        auto il = {1,2,3};       //deduced to std::initializer_list
        f(il); 
        ```
    - 0 or NULL, will be deduced as int, not pointers. 
        ```cpp
        void foo(int* i); 
        f(0);      // 0 will be deduced as int. 
        f(nullptr)   // nullptr will be deduced as int*
        ```
    - static const int member variable with declaration only
      - see [typedef_oop_temp.md](./typedef_oop_temp.md) for how to initialize static const int
        - Usually you don't need definition. 
      - **Reference are internally (also in binary) pretty much the same as pointer**
        - If you have declared it only, even with value, that's still NOT definition
        - No memory is allocated. 
        - So universal reference cannot find the actual value
        - Would fail at link time. 
        - Solution: define static const int: 
          ```cpp
          class Bar{
              static int const j = 3;       // declare with initializer 
          }; 
          const int j;    // YOU NEED THIS DECLARATION
          ```
      
    - Forwarding an overloaded templated function name 
        ```cpp
        // 1. Something that works
        void f (int pf(int));   //function trying to forward a function pointer. 
        int processVal(int); 
        int processVal(int, int);      // We have two overloaded functions
        f(processVal);    // fine, because function signature is clear
       
        //Something doesn't work
        template <typename T>
        void someFunc(T param){
          }
        f(someFunc);      //Error: You need to specify the signature of someFunc!
        ```
    - Fix: 
        ```cpp
        using FuncType = int (*)(int); 
        f(static_cast<FuncType>(someFunc)); 
        ```
    - Bit Field
        ```cpp
        struct Foo{
            std::uint32_t version:4,
                          IHL:3; 
          }; 
        void f(std::size_t sz); 
        Foo f; 
        f(f.IHL); 
        fwd(f.IHL);     //Error: fwd(const int& d) is a reference. A ref to bits cannot be created. So you need to create a copy first. 
        ```
      - fix: 
          ```cpp
          auto i = static_cast<std::uint16_t>(f.IHL); 
          ```
    - Specific to ```std::string```
      - ```char 16_t[]``` cannot be directly converted to std::string
      - If ```char　16_t[]``` is passed in as an argument and perfect-forwarded to std::string, error msg is ugly

2. Simplified Implementation of ```std::forward```
    ```cpp
      //C++ 11
      template <typename T>
      T&& forward (typename std::remove_reference<T>::type& param){      //so param is lvalue reference
          return static_cast<T&&>(param);       // Reference collapsing: if T is int&, you will get int&, if int&&, you'll get int&&
      }

      //C++14
      template <typename T>
      T&& forward(std::remove_reference_t<T>& param){
          return static_cast<T&&>(param); 
        }
    ```

## Move Semantics
1. Motivation: When you want to construct an object from an r-value object, we need to allocate memory to the temp object, then copy it over. 
	- we now want to directly "move" the r-value object into your object. **This will be a performance boost.**
	- The way we do that is by "stealing" the rvalue object address. Using **Move Constructor**
    ```
	#include<utility>
    class Entity{
        public:
        Entity(const Str& str): string_(str){} //this is actually calling string_'s copy constructor.
		 Entity(**Str&& str**): string_(std::move(str)){}   // therefore, to make universal constructor, we need to pass in the object Str&& as an rvalue from the very beginning.
		 Entity (Entity&& other){
			 	if(&other != *this){
						...
					}
			 }
    ```
 - std::move is casting to r-value reference, like (Str&&)str. 
 - **Move Semantics**
	 - r-value reference: && **When you pass in an rvalue, the move constructor will be used.**
	- You can use std::move(lvaue) to call move_constructor. 
		- **rvalue references become lvalues, after passing**
		```cpp
		Entity(Entity&& other){
		name_ = other.name_;	//BAD: other is an lvalue, whose type is rvalue reference
		name_ = std::move(other.name_);	//This is good, since other is already an rvalue type. 
			}
		```
- after std::move, lvalue cannot be retrieved, but can be assigned to and be used.  
- std::move short summary: **it casts something to its rvalue reference UNCONDITIONALLY**. 
	- Internally, std::move removes the reference and finds the type. 
		```cpp
			template<typename T> // in namespace std
			typename remove_reference<T>::type&&		// 
			move(T&& param)
			{
			 using ReturnType = // alias declaration;
			 typename remove_reference<T>::type&&; // get the type of the input
			 return static_cast<ReturnType>(param);}
		```
		- T&& can be lvalue reference, as long as T is lvalue reference. 
	- **std::move doesn't gurantee if move_constructor will be called afterwards.** 
		- std::move will respect constness, so if a const rvalue is passed in, you get const rvalue reference after. 
		- **Move Constructor only takes in T&&, not const T&&, because we might change the rvalue afterwards**
			```cpp
				const std::string str1 = "lol"; 
				std::string str2 = "hah"; 
				std::string s3(std::move(str1));			//calls the copy constructor cuz str1 is const 
				std::string s4(std::move(str2));			//calls move contructor of string. 
			```

### std::move RVO (return value optimization, since C++98)
- Motivation: only return a reference when the object's lifetime is longer than the function
  - so return std::move(tmp_obj) will return a dangling reference.
    ```cpp
    int&& foo(){
        int i = 1;
        return std::move(i);
      }
    ```
- RVO is part of "copy-elision"
  - copy elision (meaning ignoring) can happen in multiple places.  Basically, an object is created and used directly, instead of being copied to where it;s used. Happens when: 
    1. **native copy constructor vs  copy ctro invoked by =.** 
    2. **return value optimization (returning the local object from function directly)** 
      ```cpp
      Foo makeFoo(){
          Foo f; 
          return f;     // RVO takes place!
          //return std::move(f); 
        }
      ```
- RVO
  - Avoids creating temporary objects for return values. Typical use:
    ```cpp
      Bar&& foo(){
        return Bar();   //once gets constructed, it is directly used as a permanent obj outside of the loop
        // otherwise, you need to move it to another temporary object_2, then object_2 will be moved to permanent obj, then destruct it.
    }
    ```
  - NRVO (Named Return Value Optimization): a named object is returned but not copied
    ```cpp
      Bar foo(){
          Bar b;
          return b;
        }
    ```
- When RVO doesn't happen:
  - Deciding which object to return during runtime
    ```cpp
      Bar foo(){
        Bar a, b;
        if (runtime_condition){
          return a;
        }
        else{
          return b;
          }
      }
    ```
  - Return a global variable, or Parameter
    ```cpp
      Bar global_var;
      Bar foo_global(){return global_var; }
      Bar foo_param(Bar b){return b; }
    ```
  - Return by std::move()
    ```cpp
      Bar foo(){
        Bar b;
        return std::move(b);      // Disables NRVO
        }
    ```
  - Assignment: using ```operator =``` with an existing object uses copy/move ctors, no RVO!
    ```cpp
      Bar foo(){
          return Bar();
        }
      int main(){
          Bar s;
          s = foo();    // s already exists, no RVO performed
        }
    ```
  - Return a member
    ```cpp
      struct Bar{
          Widget w;
        }
      Widget woo(){return Bar().w; }
    ```

### Cautions for move, std::forward, references
1. after std::move, the lvalue cannot be assigned again. So use this if **you're sure that you won't need this lvalue anywhere else**
2. move might not be present, or it's not cheap, or the compiler chooses not to without ```noexcept``` or some lvalues cannot be moved: 
  - First, not every class has move ctor
  - std::vector::push_back requires ```noexcept``` on move ctor. Otherwise, copy ctor is used. 
  - move is cheap (constant time-complexity) because:
    - In most containers, the content of the container is stored on heap, and the container stores a pointer to it. 
    - Move in most containers is just transferring pointer ownership, then set the original ptr to null
    - std::array is not cheap. Because std::array is a C array with STL interface. 
      - So std::array stores elements individually, there's not a single ptr. 
      - Std::array will spend linear time "moving", same as copy
    - std::string under 15 chars will spend linear time moving, too. 
      - Because std::string has "small string optmization" (SSO)
      - MOtivation is storing a small string on stack instead of on heap usuallty has a performance boost
      - However, "moving" a small string is linear time as copying.

#### Universal Reference Overloading 
1. Suppose you want to log employee's information, either from their name (could be rvalue reference or lvalue reference), or their ID. Their ID could be int, or short. 
  - Therefore we are using template for the universal reference as well. 
2. functions with universal reference shouldn't be overloaded, because if you do, once you have small things like promotion, the universal ref function is called, because that can yield a match
  - **Function called sequence: regular func with exact match > templated (including universal function) func yielding an exact match > funcs needing a promotion, or needing a const qualifier, etc.** 
  - You can have perfect forwarding ctors, but **they are not recommended**
    - They may hijack copy ctor, unless you're tryiong to copy from a const object. 
      ```cpp
      class obj{
        template <typename T>
        explicit obj(T&&m): member(std::forward<T>(m)){}   // explicit bans implicit type conversion 
        
        // Since template ctor will NOT affect generating the big 5, we can still get a default ctor
        // obj(const T&); will be the signature of the default copy ctor
        }
      int main(){
        obj OB; 
        obj OB2(OB); // This doesn't compile, because you need const obj OB to call the ctor
      }
      ```
    - Hijack base-class copy ctor, when passing derived class obj in. 
      ```cpp
      class Foo : public obj{
          Foo(const Foo& r) : obj(r){}        //same as below
          Foo(Foo&& r) : obj(r){}   // will call the perfect forwarding ctor, instead of the default ctor
      }
      ```
3. Solution to overloading: 
  - Use tag dispatch, "dispatching the right work"
    ```cpp
    template <typename T>
    void logAndAdd(T&& name){
      // Implementation of logging 
      // "Tag dispatch"
      logAndAddImpl(std::forward<T> name, std::is_integral<T>()); // Wrong because std::is_integral returns int& as false
      
      logAndAddImpl(std::forward<T>name, std::is_integral<typename std::remove_reference<T>::type>()); 
      logAndAddImpl(std::forward<T>name, std::is_integral<std::remove_reference_t<T>>);   //C++ 14
    }

    //global datastructure
    std::multiset<std::string> names; 
    template <typename T>
    void logAndAddImpl(T&& name, std::false_type){    //compile time true/false
      names.emplace(std::forward<T> name); 
    }
    ```
  - SFINAE (Substitution Failure In Not An Error) to constrain universal references
    - Similar to tag dispatch, we use ```std::enable_if```, see [typedef_oop_temp.md](typedef_oop_temp.md) for this
      ```cpp
        class Person{
        public:
          // SFINAE ctor
          template <typename T, 
                    typename = typename std::enable_if<condition, T>::type>
          explicit Person(T&&); 
        }
      ```
      - use std::decay to remove reference and cv-qualifiers
        ```typename = typename std::enable_if<std::is_same<Person, std::decay<T>::type>::value, T>```
      - Universal reference + perfect forwarding is used in this ctor
      - Drawbacks: 
        - some objs can't be perfect-forwarded
        - If type-mismatches happen during perfect-forwarding, error msg can be hard to comprehend
          ```cpp
            Person p(u"Penguin");     //u "something" is char16_t, which cannot be converted to std::string implicitly. 
            // So u"Penguin" will be perfectly forwarded to Person(const std::string&) due to 
            // std::enable_if. 
          ```
        - Solution is to add static_assert with **std::is_constructible**
          ```cpp
            class Person{
              public:
                // SFINAE ctor
                template <typename T, 
                          typename = typename std::enable_if<condition, T>::type>
                explicit Person(T&&){
                    static_assert(std::is_constructible<std::string, T>::value, "Error: type T cannot construct std::string"); 
                  }
              }

          ```     
### Misc
1. std::ref 
  - Creates a ```reference_wrapper``` object that acts like a reference.
  - Uses 
    1. in std::thread, cuz it copies arguments into func
      ```cpp
      int i = 3; 
      void func(int&); 
      std::thread(func, std::ref(i)); 
      ```
    2. in a container. 
      ```cpp
      int& arr[] = {x,y,z};     //illegal
      //use reference wrapper instead
      reference_wrapper<int> arr[] {x,y,z};
      ```
2. std::reference_wrapper TODO
    - ```std::reference_wrapper::get()```

3. ```std::ref``` vs ```std::reference_wrapper```
    - ```std::reference_wrapper``` wraps around a ptr, copyable and movable. Not working with rvalue references.
    - ```std::ref``` returns an ```std::reference_wrapper``` object
    - ```template <typename T>``` will usually be by-value, except this case
        ```cpp
        foo<int&>(f);
        ```

