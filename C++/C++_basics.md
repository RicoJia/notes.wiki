========================================================================
## Namespace
========================================================================
1. When you see INSTANTIATION A::B ... A 只可能是namespace， 而不会是parent。
2. rename your namespace with an alias ```namespace on = one::nested;```
### Define helper functions for another namespace
E.g, when you want to compare two objects (in a vector, etc.), you need == for that purpose. 
Therefore. you can define something like 
``` cpp
namespace geometry_msgs{
    bool operator== (const Point &p1, const Point& p2)
}
```
========================================================================
## Operators
========================================================================
1. scope resolution operator :: 
    - what is :: in C++? this is for global variable
        ```cpp
        int global_var; 
        void Foo(){
          int global_var; 
          ::global_var = 3; 
        }
        ```
2. Lexical Scoping {}, good for managing RAII resources (mutex locks), etc. [TODO]
3. "" is only for string, '' is for a char
4. precedence
	-  right associative and precedence: same precedence will go from right to left: *a++=*b++
这个是 *(a++) = *(b++) 而 a++ 先return, 再evaluate。 所以: *a = *b; ++a;++b; 
	- chart: 
		```cpp
		tier 1: 
			::	scope resolution
		tier 2: 
			. -> [] member access
			a++ a-- 
		tier 3: 
			++a, --a; (so ++a++ will execute a++ first)
			& addr
			*a dereference
		tier 4: 
		tier 5: 
		tier 6: a + b (so *a + 1 is not *(a+1))
    tier 7: >> << 
    tier 8: 
    tier 9: 
    tier 10: 
    tier 11: 
    tier 12: 
    tier 13: | 
    tier 14: 
    tier 15: 
    tier 16: = assignment, a?b:c
    tier 17: , 
		```
  - Implementing a++: 
    ```cpp
    class Foo{
        public: 
        // Note that you're returning Foo here. 
        Foo operator ++(int);   // This is sucky but the only way to implement the postfix a++, by using a dummy
      }
    ```
  - Example
    ```cpp
      std::unique_ptr<std::vector<int>> data = std::make_unique<std::vector<int>>(std::vector<int>(4,2));
      for (auto& i : ((std::vector<int>)*data)) printf("%d", i);
    ```

5. sizeof: returns the number of bytes, 
	- **works with array, but not ptr.** 
		```cpp
		int arr[]={1,2,3,4,5};
		int* arr_ptr = arr; 
    cout<<sizeof(arr)<<endl;		//works
    cout<<sizeof(arr_ptr)<<endl;		//doesn't work
		```
### Assert
1. assert
    ```cpp
      #include <cassert>
      assert(0);
    ```

### Using 
- Uses
  - replace typedef
    ```cpp
    typedef std::unique_ptr<int> p; 
    using p = std::unique_ptr<int>; 
    ```
  - **[REVIEW]** Template Alias: **short hand for a templated struct or class**
    ```cpp
    template <typename T>
    struct MyList{
        std::list<T> list_; 
      };      //It's just a std::list with a templated param. 
   
    //Use: 
    template <typename T>
    using MyList = std::list<T>; 

    MyList<int> ls;
    ```
    
========================================================================
## iostream
========================================================================
- Basics
	- Structure
	```
	ostream -> ofstream
						-> fstream (so fstream can access both)
	istream -> ifstream 
	```
		- Note: so if you have #include <fstream>, you can get both ifstream and ofstream. 
	- You can only write to any output stream, and read from any input stream. 
- cout 
  - is thread-safe. 
  - is a stack (LIFO). 
- General Cautions
  - **Do NOT copy streams**, because a stream might contain bits that have & haven't been read, copying a stream doesn't make much sense. The copy constructor of stream has been disabled. 

### ofstream - output file stream
1. automatically destructs when goes out of scope (exception safe)
	```cpp
    //write to file
	ofstream
    write.open("test3.txt)
    write << "Scores " << 85 << " " << 73 << " " << 99 << endl;
    write.close();
	```
### ifstream 
1. Basic Example
	```cpp
    //read from file
	ifstream; 
	string s; 
	int score1;  
    read.open("test3.txt)
    read >> s >> score1; //This reads the first line 
    
	// This is how you read the whole file
	std::stringstream strStream
    strStream << inFile.rdbuf(); //read the file, .rdbuf() returns std::filebuf*
    std::string str = strStream.str(); //str holds the content of the file

    read.close();
	```

2. read chars into vector
  - ```istream_iterator``` is an input iterator, its ```++``` uses operator ```>>```
  - it has an end of stream iterator, which is constructed out of nothing.
    ```cpp
    #include <iostream>
    #include <iterator>
    #include <fstream>
    #include <vector>
    std::ifstream is("numbers.txt");
    std::istream_iterator<double> start(is), end;
    std::vector<double> numbers(start, end);
    ```

### other streams
1. ```cout<<uint8_t will print a char! ```
2. ```std::ifstream``` is also not copyable but movable

### std::initializer_list
- initializer_list
  - c++ 11 invented **initializer_list**, which unifies copy construction with ().
  - initializer_list can be used as a template variable as well.
    ```cpp
      void foo(std::initializer_list<int> li){
          for (std::initializer_list<int> it = list.begin(); it != list.end(); it++){
              vec.push_back(*it);
            }
        }
    ```

### Enum
- Basics
  - enum color {black, white} is callled **"unscoped enum (C++98)"** 
  - scoped enum's Default type is int,  unscoped enum doesn't have a default underlying type. But you can specify them for both cases. 

- Unscoped Enum vs scoped enum **[REVIEW]**
  - **Caution: unscoped enum leaks names, while scoped enum doesn't pollute namespace**
    ```cpp
    enum Color{red, black}; 
    auto red = false;   //red has been defined in enum, you can't use it
    Color c = red;      //this is legal, but will polute namespace

    enum class Color_2{white}; 
    auto white = false;   //this doesn't leak names.
    Color C = white;    //Not good!!
    Color C = Color::white;   //this is findSmaller
    auto C = Color::white;    //also fine
    ```
  - **Caution: unscoped enum may convert to double implicitly, while scoped enum doesn't have such a problem**
    - So you must use static_cast to explicitly convert it.
    ```cpp
    enum Color{
        black, red
      }; 
    Color c = red; 
    if (red < 14.5);    //THIS IS LEGAL, so it's bad 
   
    Color_2 d = Color_2::red; 
    if (d < 14.5);    // illegal
    if (static_cast<double> d < 14.5)
    ```
  - **Caution: unscoped enum requires extra work to be forward-declared, scoped enum doesn't**
    - unscoped enum doesn't have a default underlying type, for scoped type, the default is always int. 
    - So compiler needs to determine unscoped enum's size
      - Usually compiler will find smallest type such as char, but it might trade size for time.
    - So if you want to forward declare unscoped enum, you must specify size
    - You can also specify size on scoped enum for forward declaration
      ```cpp
      enum Color{
          red = 0
          black =  0xFFFFFFFF
        };    //This may happen

      enum class Color_2 {red, black}; 

      // In another file
      enum Color: std::uint32_t;  //this is valid
      enum Color_2;     // This is valid

      enum Color_2: std::uint32_t;    //this is also valid
      ```
  - **Advantage of unscoped enum: design pattern for looking up a field in tuple, using its implicitly conversion** **[REVIEW]**
      ```cpp
      using UserInfo = std::tuple<std::string, std::string, std::size_t>; 
      enum Fields{uiname, uiEmail, uiReputation};   //store the field number 1,2,3 as uiname ... 

      UserInfo info; 
      auto val = std::get<1>(info); // I can't remember what field 1 was ... 
      auto val = std::get<uiname>(info); 
      ```
      - Using scoped enum will be much more verbose: 
        ```cpp
        enum class Fields{uiname, uiEmail, uiReputation};   //store the field number 1,2,3 as uiname ... 
        auto val = std::get<static_cast<std::size_t>(Fields::uiname)>(info); 
        ```
### iomanip
```cpp
#include <iostream>
#include <iomanip>
#include <ctime>
 
int main()
{
    std::time_t t = std::time(nullptr);
    std::tm tm = *std::localtime(&t);
    std::cout << "ru_RU: " << std::put_time(&tm, "%c %Z") << '\n';
}
```

- POD (plain old data, i.e, no ctor or dtors)
========================================================================
## Functions 
========================================================================
### Passing a Function
1. Passing function as argument and having default argument:```func( double another_func = func2)```
  -  **should only be defined once in class declaration or definition, but not at the same time!!**

### Inline Functions
1. 一个完整的function call 会callee give the function control -> cpu find the instruction addresses, puts them on stack -> execute function instructions -> return the values to predesignated memory-> return control to the callee function. 

2. 当你return control to the callee function 相对耗时很长时（你实际function很短），你可以减少这个control 所谓switching time （overhead），因为这些短的程序可能会被经常调用。所以你可以搞inline func(){}... 这个inline是一个request（不是一个command） 给compiler，让compiler把整个程序copy到callee里边。
	
3. Inline function - 【one definition rule】所以你要在h file 中把整个的declaration 都要写出来，不然有可能会有overloading【？？？】

4. Header File: 每个std中的类型都有一个header file。如std::string，所以你要 #include <string>

5. In a class, 
    - functions defined inside the class is implicitly inline. So this is bad:
    ```cpp
    class Foo{
        public: 
            inline int lol(){return 1; }    //inline is redundant here
    }
    ```		 
    This is good: 
    ```cpp
    class Foo{
        public: 
            int lol(); 
    }
    inline int Foo::lol(){return 1; }   //this is good. 
    ```
    
    - Virtual functions cannnot be inline, since they're resolved during run time. 
		- override is an identifier that enforces cpp to check for a virtual base class. If there's not one, there will be an error. 

### Control-Flow
- switch case? **[REVIEW]**
	- break is optional. If omitted, control will go on until reaching the next break. 
  - default is optional too. 
    ```cpp
    switch(var)
      case 1: break; 
      default: 
    ```
- try-catch
  - you can have multiple catch statements: 
    ```cpp
    try {
      // code here
    }
    catch (int param) { cout << "int exception"; }
    catch (char param) { cout << "char exception"; }
    ```

========================================================================
## Keywords
========================================================================
### Storage Specifiers
- C keywords
  - static
  - auto (automatic, in functions, etc.)
  - register

- mutable

- thread_local  
  - global/static variable but actually has a copy in each thread
    - declared using ```thread_local``` keyword
    - If a thread never touches  a thread_local variable, the variable may not even be initialized. 
  - Useful in random number generator. 
    - you need a seed for each thread. It can appear static/global, but actually each thread has a copy
    - If you use a true global variable, other threads can interfere. 
    - local variable will get initialized everytime, so you get the same number. 
    - **Only variable name matters**
  - Example 
    ```cpp
    #include <thread>
    // thread local variable appears to be static/global
    thread_local int i=0;   // you don't have to always initialize thread local variable. 

    void f(int newval){i=newval;}
    void g(){ std::cout<<i; }
    void threadfunc(int id){
        f(id);    // each thread gets its copy of i. 
        ++i;
        g();
    }

    int main(){
        i=9;    // the main thread copy of i
        std::thread t1(threadfunc,1);
        std::thread t2(threadfunc,2);
        std::thread t3(threadfunc,3);

        t1.join();
        t2.join();
        t3.join();
        std::cout<<i<<std::endl;

        //you may get 2349, 3249...
    }
    ```
  - When you pass in a pointer, it's just a normal pointer 
    ```cpp
    thread_local int i=0;
    void thread_func(int*p){
        *p=42;
    }

    int main(){
        i=9;
        std::thread t(thread_func,&i);
        t.join();
        std::cout<<i<<std::endl;    // now you get 42
    }
    ```


### explicit
- 但是你要有explicit，即explicit foo(int n,int m=20):num(n),num2(m){}，那么这种type conversion 就被禁止了，你只能有foo bar(3) 而不是foo bar = 3; 
  - When a ctor has only one argument, then it becomes a conversion ctor
    - **So this ctor can either implicitly or explicitly cast the single argument to an object** 
  - **Explicit will ban (and only) ban that implict conversion** 
    ```cpp
    class Foo{
        explicit Foo(double r = 0.0, double i = 1.0); 
        bool operator== (Foo rhs); 
      }
    int main(){
        Foo f1(3.0); 
        if (com1 == 3.0)      //Without explicit, this is legal: 3.0 will be IMPLICITLY converted to a temp Foo object. 
          // Now with explicit, this is banned. 
          ...

        if (com1 == (Foo)3.0)       // This is still legal, cuz explicit will ONLY ban implicit conversion. 
      }
    ```
  - explicit 只能用在class definition 里面。
  - explicit: 只有constructor, conversion operators need this	
### =delete
- Motivation (C++11)
  - We want to prohibit using some functions. 
- Basics
  - **delete** works on **ANY FUNCTION**
  - in C++98, there's an equivalent - declaring a class and delibrately having it undefined
    - but that doensn't work outside classes, and not fully inside class. 
- Uses & Comparison with C++98 equivalent
  1. Use in a class - the only functions we don't want is the automatically generated ones. Say we don't want users to use copy constructors
  ```cpp
    class Foo{
      public: 
        Foo& (const Foo&) = delete;   //C++11 way, the better way
      private: 
       Foo& (const Foo&);     // C++98 way, so either no access to this function, or child/friend classes will get an error.  
    }
  ```
    - As a convention, delete functions in a class is always place d in public
      - That's because on some compilers, they might complain about the function being private. So here you have a better error msg.  
    - In C++98, **class is the only place that you see a declaring undeclared private function**, no other places, while =delete can be used anywhere, on any function
    - In C++98, if there's an error, you'll only see that during link-time. 
  
  2. Non-member functions - C++98 cannot deal with this
    ```cpp
    bool isLuckyNumber(int number){...}   // This is what we want
    bool isLuckyNumber(char number) = delete   // Not what we want
    bool isLuckyNumber(double number) = delete   // Not what we want
    ```
      - Caution: float will be banned here too as a side effect, because **float will always implicitly convert to double**
      ```cpp
        float i = 3.5; 
        isLuckyNumber(i);     // Not work!
      ```
  3. Templated Functions
    ```cpp
      template <typename T>
      void processPointer(T* ptr){
        ...
      }

      //Now we want to ban void*, char*, because 1. you can't increment void*, 2. char* is always a pointer to a c_str. 
      template <>
      void processPointer(char* ptr) = delete; 

      template <>
      void processPointer(void* ptr) = delete; 

      template <>
      void processPointer(const char* ptr) = delete;

      template <>
      void processPointer(const void* ptr) = delete;
    ```
      - In a class, you **CAN'T** do it in C++98 way, because template specialization cannot be private. 
        ```cpp
        class Foo{
            public: 
              template <typename T>
              void processPointer(T* ptr){
                ...
              }
              template <>
              void processPointer(const void* ptr) = delete;   //C++11, Works!
            private:
              template <>
              void processPointer(const void* ptr);   //C++98, error

                }
              ```
### Null ptr and null pointer
- NULL vs nullptr
	- NULL is a just macro of integral type, with values 0 or 0L (long int). These values are also called "null pointer constants". In C, Null could also be ```(void*) 0```;  
		```
		void castSpell(int spellID);
		castSpell(NULL); 	//this works!
		```
	- Other dangers of NULL or 0: 
		- other programmers don't know if this is pointer type
		- Yeah NULL or 0 works with smart pointers individually, but templates can only deduce them as int type. Which causes a problem
			```cpp
			template<typename FuncType, typename PtrType>
			decltype(auto) lockAndCall(FuncType func, // C++14
			 PtrType ptr)
			{
			 return func(ptr);
			}

			void func(std::unique_ptr<int> ptr_1){}

			int main()
			{
				lockAndCall(func, NULL);		//this causes problem
				 return 0;
			}
			
			```
	- nullptr is 
		- a const expression evaluated at value 0, of type std::nullptr_t
		- convertible to pointer types, but it's not an integral type. 
		- **Always use nullptr instead of NULL!**	
        
### noexcept (Need further work)
- Motivation: 
  - a function specifier to tell the compiler: it's okay to generate some optimized code for this function.
  - So stack-unwinding is ommited for functions declared ```noexcept```. 
- Basics
  - noexcept is just a compile time specifier, so code will be optimized. 
  - Or noexcept(Some_func); can be used to tell if a function has noexcept
    - potentially throwing vs non-throwing code: 
      - potentially throwing: 
        - regular funcs, 
        - user-defined constructors
        - operators such as new
      - Non-throwing: **if a user defined one uses a potentially throwing func, it will become potentially-throwing** 
        - default ctor
        - The big five (copy ctor, -, move ctor, =, dtor)
    - e.g
    ```cpp
      noexcept(5+3);    //return true, int are non-throwing
      noexcept(some_struct{})   //return true, default ctor is always non-throwing 

      void func() noexcept{}
      noexcept(func());     //returns true
      void fake_noexcept() noexcept{std::throw -1; }
      noexcept(fake_noexcept())     //still return true, because noexcept just checks the compile time guarantee of things. run-time doesn't matter. 

      void no_gurantee_func(){}
      noexcept(no_gurantee_func());     //return false
    ```
  - If there IS one exception coming out of a function declared noexcept, then ```std::terminate``` is called, no stack-unwinding is called. 
  - C++98 style: 
     ```cpp
     int lol(params)throw();
     int lol(params)noexcept; 
     ```
- exception safety levels: 
  - no fail: function never fails, such as std::move, std::swap, erase, unique_ptr operations, 
  - no throw: it might be able to fail, but no exception is emitted, like: **destructors, memory deallcation, cleanup functions.** 
  - strong guarantee: exception can emit, but no memory leaks, program state will remain unchaged. 

- Usage
  - to permit a function to/not to propagate exeptions
   ```cpp
      void bar2 () noexcept{throw std::runtime_error("lol"); }
      void foo() noexcept(0==1) {throw std::runtime_error("oops"); }  //this is always going to propagate, as 0==1 is false, so we don't switch on noexcept
      void bar() noexcept(1==1){throw std::runtime_error("oops"); }   // always no exception emitted from ths function. equivalent to bar2. 
   ```
   - Actually, **std::vector, and other STL containers, do need NOEXCEPT for move semantics; otherwise, copy is used**
   SO DECLARE YOUR MOVE CTOR noexcept, if you're sure!!!
    - std::vector, std::deque, has insert, push_back... they all make "strong exception gurantee ": it's okay to fail, but the programs state will be restored. 
    - With non-noexcept copy ctor, this is achievable: you copy all vector elements back to their original location.m 
    - But move is different: once you've moved an obj, moving the objects back to their locations might yield problems too. 
- Cautions: 
  - **It's easy to add noexcept at the beginning, but it's hard to take it off, as it's part of the interface. your clients will rely on this.** 
  - If you're not sure whether to include it, just don't

### std::exceptions
1. run_time error
    ```cpp
    #include <exception>
    try
    {
        if (badThingHappened)
        {
             throw std::runtime_error("Something Bad happened here");
        }
    }
    catch(std::exception const& e)
    {
        std::cout << "Exception: " << e.what() << "\n";
    } 
    ```

### Misc
- ' (C++14) ```int i = 100'000;```
========================================================================
## non-STL Tool functions 
========================================================================
1. static_cast: your compilation will fail, if bool (**has to be available during compile time**) is false (c++ 11)
  ```cpp
    static_assert(1>2, "hehe");   //error: static assertion failed: hehe
  ```
  - Pros: better than ```#error```, because ```static_assert``` happens after pre-processing
2. Can executables compiled in c++11 use a library compiled with c++20? compile using C++20 the whole thing
  - ```-O3``` is an optimization 

========================================================================
## STL functions 
========================================================================
### Arithmatic
- ```<cmath>```
  - std::ceil() - the next larger int
  - std::floor() - the next smaller int
- std::equal()     比较两个vector
- infinity
    ```cpp
    #include \<\limits\>\
    double a = std::numeric_limits<double>::infinity();
    \>\ or \<\ both gives you false!
    != is false, == is true. 
    (for int you don't have a true infinity std::numeric_limits<int>max(); )
    b. #include <cmath>
        isinf(double)
    ``` 
- std::abs() in <cstdlib> only takes in integers, but in <cmath> it takes in floats.  you can use std::fabs() for floating point uses. 
- std::count(beg_itr, end_itr, 'target'); 
- std::abs vs std::fabs
  - cmath's abs(-2.5) outputs 2. std::abs will output 2.5, because it has type overload.; 
  - abs and fabs are there for backward compatibility. **So just use std::abs.** 
- std::isnan()
- std::numeric_limits<double>::quiet_NaN();
- std::plus
  ```cpp
  #include <functional>   //std::plus
  //Definition
  template <typename T>
  struct plus{
      T operator(const T& x, const T& y){
          return x + y; 
        }
    }

  // Example
  std::transform(arr1, arr1 + 4, arr2, results, std::plus<int>);  //C++ 11
  std::transform(arr1, arr1 + 4, arr2, results, std::plus<>);  //C++ 14
  ```
  - standard operator's type can be omitted in C++14, so ```std::plus<int> -> std::plus<>```

### Algorithm
1. ```std::accumulate``` acceptable forms: 
    1. simple summing
        ```cpp
        sum = std::accumulate(vec.begin(), vec.end(), 0.0); 
        ```
        - Note: sum will be casted to int, even if ```std::vector<double> vec``` : 
        ```cpp
        sum = std::accumulate(vec.begin(), vec.end(), 0); 
        ```
    2. Other accumulative tasks: 
        ```cpp
        T accumulate(Iterator first, Iterator Last, T init, Binary_Operation op){
          for(; first != last; ++first){
            init = op(std::move(init), *first); 
          }
        }
        ```
        - E.g, 
        ```cpp
        std::accumulate(vec.begin(), vec.end(), 1, [](int product, int b){return product*b}); 
        ```

2. max_element
  ```cpp
  #include <algorithm>
  std::max_element(begin_itr, end_itr, policy)
  **注意， 如果vector 自己是空的话，max_element 本身只是返回vec.end(), 但是你要dereference 的话，那么你就会有error！**
  ```

3. std::min() 
    ```cpp
    // find min between 2 nums
    #include <algorithm>
    std::min(a,b, [](A& a, B&b){return a.something \<\ b.something}; ); 
    // find min in a list
    std::min({a,b,c...} compare)  // returns the smallest in the initializer list!
    ```
    - std::min(unsigned int, int) is not allowed!

4. **在用partition, transform 等时，你的predicate 的argument是\*(itr), 而不是iterator 本身**

5. std::transform
    1. unary operations
      ```cpp
      // Definition
      transform(Iterator inputBegin, Iterator inputEnd, 
               Iterator OutputBegin, unary_operation) 
      // example: increment a number in an array
      int arr[] = {1,2,3,4}; 
      n = sizeof(arr)/sizeof(int); 
      std::transform(arr, arr+n, arr, [](int x){return x+1;})
      ```
    2. binary operation
      ```cpp
      // Definition
      transform(Iterator inputBegin1, Iterator inputEnd1, Iterator inputBegin2, 
                Iterator outputBegin, binary_operation)
      // Example: arr_1 - arr 2 
      int arr_1[] = {1,2,3,4}; 
      int arr_2[] = {1,2,3,4}; 
      int result[5]; 
      std::transform(arr_1, arr_1+4, arr_2, result, [](int i1, i2){return i1 - i2; }); 
      ```
      - ```std::transform(It1 it1_begin, It1, it1_end, It2 it2_end, It3 out_begin, [](const Type1& a, const Type2&b){return something})```

### Others 
1. Classic Literals
    ```cpp
    42    //int
    2.4   //double
    3.2F  //float
    'w'   //char
    32ULL //unsigned long long 
    0xD0  //Hex
    "cd"  //c-style string 
    ```
2. ```std::literals```: **No underscores**
    - "Hello"s, std::string literal (not c-string literal!, C++14)
      ```cpp
      #include <iostream>
      cout<<"Hello"s; 
      ```
    - 0b10: a binary number literal
      ```cpp
      cout<<0b10; //you get 2;
      ```
    - complex<double> 5i
      ```cpp
      using namespace std::complex_literals;
      std::complex<double> z4 = 1.0 + 2i;   //ONLY double + 2i, no int!!
      std::cout << z4<< '\n';
      ```
    - std::chrono_literals:  (C++14), **Have to have using namespace std::chrono_literals**
      - 5h, std::chrono::hours
      - 5min
      - 5s
      - E.g
        ```cpp
        #include<chrono>
        int main(){
          using namespace std::chrono_literals; 
          cout<<1h/30min;       //you'll get 2
          std::this_thread::wait_for(40ms);
        }
        ```
    
3. User Defined Literals: UDL
    ```cpp
    long double operator"" _kg(long double x){return 1000*x;} 
    long double operator"" _g(long double x){return x;} 
    long double weight = 3.6_kg; 
    3.6_kg/2_g; 
    ```
    - only suffix form is supported for UDL (e.g, _kg)
    - UDL is treated as a call to the literal operator ""

4. timing 
    ```cpp
    #include <chrono>
    auto start = std::chrono::system_clock::now();
    pf_-> multi_threaded_sum(vec);
    auto end = std::chrono::system_clock::now();
    cout<< "multi_threaded time: "<< (end - start).count() <<endl;
    ```

### macros
1. What is a macro: it looks a like a function, but processed during compile time (scripted derivative). *Why does it exist: because this is from C.*
``` #define square(x) x*x```
or if you need to have more lines
``` 
 #define cube(x) x * \
    x * x
```

2. **It's dangerous, because it is a simple substitution**
example: 
``` cpp
int a = 3; 
square(a+2);        // you think it will be (3+2) * (3+2), but actually it will output 3 + 2 * 3 + 2, because it's simple substitution. one fix is #define square(x) (x)*(x)
```
**The first step is a simple string substitution, no semantic testing**

3. Macro invokation do not need ; at the very end. So you want to use that as a distinction from regular functions. Also, name is mSOMETHING(). Otherwise, you might get funny compilation msgs.
  
4. **What do you do instead? use inline functions.**
- Inline func is also expanded at the time you invoke it. But *Inline is processed by compiler (compilation), while macro is expanded by pre-processor.*
	- the function is copied and expanded to the function call. 
- Inline can access all members in a class, macros do not. 
- Short class member functions will automatically go onto inline.  

### For each
- std::for_each
```cpp
#include<algorithm>
std::for_each(begin(numbers), end(numbers), [](int num){do stuff});
```
- for each loop:  **array will also return a reference/copy!**
  ```cpp
    int arr[] {1,2,3}; 
    for (int x : arr) cout<<x; 
  ```
- ```std::for_each```  
  ```cpp
  #include <algorithm> 
  void func (const int& i){};
  int main(){
    std::vector<int> vec {1,2,3}; 
    std::for_each(vec.begin(), vec.end(), &func); 
  }
  ```

### Bit manipulation 
1. basic 
```
#include<bits/stdc++.h>
std::bitset<16>bin_num(integer); 
bin_num.count();        //# of 1s
```
  - i = (i<<2); **Don't forget that i<<2 cannot modify i!!**
2. Bit field: Can effectively reduce the size of a struct. **coming from C**
  ```cpp
  // C
  struct {
   unsigned int age : 3;    //only 3 bits long
  } Age;

  int main(){
    Age.age = 4;    // will get 4
    Age.age = 8;    // will get 0
  }   

  //C++
  Age A; 
  A.age ... 
  ```
### Sort and Iteration
1. ```std::for_each()```: 给每个ｅｌｅｍｅｎｔ　做东西, 按照顺序来。
    (begin, end, my_func)
2. nth_element: using introsort.

3. std::transform 
    ```cpp
    #include <algorithm>    
    (s1.begin(),s1.end(),to_append_iterator,func): 这个时在s1中iterate, 把每个iterator。
    ```
4. std::advance
    1. iterator only? yes.
    ```cpp
    #include <iterator>
    std::advance(it, distance);
    ```
    2. what if out of limits?
      - if distance < 0, decrement
      - If distance out of bounds,**undefined behavior**
  - increment for loop not by ++
    ```cpp
    for(auto start = id; start < test_vec.size(); start += num_threads){}
    ```

### c functions
- memset
  ```c
  #include <cstring>
  memset(void *str, int ch, size_t n);  Copies n char to str. 
  ```
	- undefined behaviours:
    - if n is greater than what str can hold
       - ch cannot be copiable (like not a c struct, array, scalar)
       - **DO NOT USE THIS IN INT ARRAYS!!! it works by writing byte by byte, (int has 4 bytes, so you only want to write once!!)** 
- memcpy (void* destination, void* src, size_t num);   //copies value directly.  
- cmath functions: ```std::pow, std::log2```
  ```c
  #include<climits> INT_MIN; 
  #include<cmath> 
  std::pow(2, n); //2^n 
  log2(bin_num)           //the most significan bit. 

  #include<cstring> std::memset;
  printf("%u, %lu, %c", unsigned, long_unsigned, char); 
  ```

- Logging:
  - __FILE__, __FUNCTION__ are useful for generating logs
  - they're macros
    ```cpp
    #include<iostream>
    using namespace std;
    int errorLog (const char* file, const std::string& msg){
       cerr << "[" << file << "] " << msg << endl;
    }
    #define LOG( msg ) errorLog( __FILE__, msg )
    main() {
       LOG("This is a dummy error");
    }
    ```
- Sleep 
  ```c
  #include <unistd.h>
  sleep(10);    //sleep for 10 seconds
  ```

========================================================================
## System commands
========================================================================
1. exit
- exit() exits the whole program, where return just returns to the caller stack. exit(0) means successful, exit(1) means unsuccessful.

2. X86 uses little endian, some ARM uses big Endian


========================================================================
## C++20 Features 
========================================================================
1. Designated Initializer
   - Definition
    ```cpp
    struct bar{int x;};
    struct foo{int a; char c = 'a'; bar b;}; 
    foo{.a = 1};    //.a is called a designator. 
    ```
   - Wrong examples
   ```cpp
    foo f1{.a=1, 'b'}; //mix the designator and the non-designator
    foo f2{.c = 'b', a = 1} //out of order
    foo f3{.a = 1, .a = 0};     //duplicate initialization
    foo f4{.b.x = 42; }     //nested initialization   
   ```  
   - Right examples
   ```cpp
   foo f1{.a = 1 }      //c will remain 'a', b will be {x=0;}, default initialized. 
   ```
   - 
   
========================================================================
## Common Error Messages 
========================================================================
1. segfault 
	- might caused by infinite loop (stack overflow). **weird thing is step will return segfault even if an infinite loop is not here but behind it** 
	- You may not have a constructor for your input.
	- pointer might be null. **So a good habbit is to always do a pointer check**
2. expected initializer before - You might have forgotten a ";"
3. undefined reference to some function:
	- 有可能是你namespace 没搞对
	- compiler 不兼容
	- 还有就是input type 不对，比方说geometry_msgs::TransformStamped 放到geometry_msgs::Transform 里边。　
4. xx does not name a type
	- check if CMakeList.txt has properly imported it
	- check if your header has included it (your header file may be wrong!!)
	- check if you already have a namespace. 
5. colon : is used when you have 
	- a constructor,  you need to initialize it
	- inheritance
6. vector <int> v(3);, not v{3}! that's initializer. 
7. **SUPER TRICKY**: do not do (unsigned int i = 2; i >= 0 --i). because once i is below 0, it will actually be 4294......! use int instead for all i.  
. ```class{}**;**``` 
	- I need to specifically do: mtx_ptr_(std:: make_unique<std::mutex>) to allocate resources in constructor?
8. constness
	- **always have const member functions, so you can have const objects. Inside those const functions, make sure you use const member functions. **
	- Else you may see an error like this ![image](/a/raw/b/error_pics/constness.png)
	- you don't need all members variables to be const if you wanna have const object. 
9. "Implicit declaration of function": you're missing a function declaration in .h file
10. Do not have the same variable and function name!! Else they'll be mixed
11. When you see ```_Allocator...```, you should know this is vector resizing. 
12. ```Invalid use of incomplete type```  - you must include <.h> file, otherwise you see the error
    - Incomplete type: type whose size cannot be determined.
    - to create an incomplete type: 
      ```cpp
        struct student*ps; 
      ```
    - Declare the same type later. 
13. multiple definition: (see [c++ compilation](./C++_Compilation_Linking.md))
14. when you do ```cout<<some_unsigned_char```, it may not be displayed! **Need to convert it to int**

15. ```error: invalid use of destructor '~util::Camera_Streamer' as a type```
    - You might have ```  ~Camera_Streamer::Camera_Streamer() {} ```
    - Correction will be ```  Camera_Streamer::~Camera_Streamer() {}```

16. ```invalid declarator before '&' token``` - maybe you forgot namespace in ```namespace::func()```

========================================================================
## Lesson 
========================================================================
1. check type if you don't get what you want: ```bool a = 10; //ofc you don't get the right thing```

### LEETCODE tricks
1. Do not use memset. 
2. str.substr is powerful.
3. heap overflow means you're trying to access a non-existent arr element.  


