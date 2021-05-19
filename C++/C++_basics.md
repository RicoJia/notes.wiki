## Namespace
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
## Operators
1. scope resolution operator :: 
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

5. sizeof: returns the number of bytes, 
	- **works with array, but not ptr.** 
		```cpp
		int arr[]={1,2,3,4,5};
		int* arr_ptr = arr; 
    cout<<sizeof(arr)<<endl;		//works
    cout<<sizeof(arr_ptr)<<endl;		//doesn't work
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
    
## iostream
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

## Functions -----------------------------------------------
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
### Switch CASE
- switch case? **[REVIEW]**
	- break is optional. If omitted, control will go on until reaching the next break. 
  - default is optional too. 
    ```cpp
    switch(var)
      case 1: break; 
      default: 
    ```

## iterator -----------------------------------------------
1. Basics
  - iterator algebra 
    - adding two pointers/iterators together e.g, a+b， 两个都有address. 所以你无法a+b, 只能a-b!
  - Iterator types: 
    - output iterator: output_iterator ++ 是可以指向下一个元素的
    - **back_inserter 是一种output iterator， ostream_iterator<something>(cout, " ")也是output iterator**  
      ```cpp
      #include<iterator>
      std::copy(vec.begin(), vec.end(), std::back_inserter(vec2));  // back_inserter is a library function that constructs a std::back_insert_iterator. Equivalent to std::back_insert_iterator< std::vector<int> > back_it (vec2)
      it = something;     // This will call push_back() on the container. So the container should have push_back. *, ++ does not work on back_inserter.   
      ```

2. Const Iterator
  - 什么是const iterator? 是iterator over const type. 所以， 他是node_itr<const T>。 const T 在这里成为了type. Const iterator can point to different const objects.  
    - **General rule of thumb: use const_iterator if you're not modifying any element.** 
    - **const_iterator: const object 需要const_iterator 来access** 
  - C++98, C++11 and C++ 14 const_iterators, 
    - C++98: don't use const_iterator, as there's no portable way to convert const_iterator -> iterator
    - C++98: vector.insert(iterator),**const_iterator here won't work, you must have a regular iterator** 
    - C++11: vector.insert(const_iterator, 1998), more practical. 
    - C++11: non_const_vector.cbegin() can give you the const_iterator. 
    - C++11: std::begin is introduced. 
      ```cpp
        std::begin(const_vector) will give std::vector<int>::const_iterator. 
      ```
    - C++14: std::cbegin(), std::rbegin() is introduced. 
      - C++11, you can define your own cbegin: 
      ```cpp
        template <typename Container>
        auto cbegin(const Container& c)
        -> decltype(std::begin(c)){
          return std::begin(c); 
        // yields const_iterator
        }
      ```

4. Design your own iterator
    1. Design your own const_iterator: make it a template, and add bool to see if it's constant iterator
    ```cpp
	    #include<type_traits>
	    template <typename T, bool is_const = true>           
	    //we need to make this a separate class because of b++ and it cannot be in class ls for the 					underlying ls object
	    class node_itr              //= , != can be synthesized.
	    {
	    public:
	        typedef typename std::conditional<is_const, node<T>*, node<T>* >::type node_T_ptr;}
    ```		
		    
    2. iterator 要可以转化为const_iterator， 但是const_iterator 无法转化为iterator。 同时要保证iterator =iterator, const_iterator = const_iterator. 如下是一个copy constructor
    ```cpp
      node_itr(node_itr<T,true>& n):data(n.data){} //for conversion bw non-const to const.
    ```
      - 你不用在定义其他的，因为synthesized = 就是要copy 你指向的address，进而如果你modify 了一个object，你的iterator 有可能被Invalidate.	
      - 你需要unqualified type (比方说去掉const volatile int 中的const volatile)来，这样你的pointer也是unqualified,也就有了弹性。不过，你需要用std::remove_cv_t来转换iterator 到const iterator.  (c++14)

    3. 一定要保证使用iterator 时，你用pass by value, 而不是pass by reference
        ```cpp
          ls(const_iterator b,const_iterator e){uncrear(); ls_crear(b,e);}
        ```

    4. 可以考虑当std::iterator 的child class
        ```cpp
        template<class Category, class T, class Distance = ptrdiff_t, class Pointer = T*, class Reference = 				T&>. 
        Argument 1: check out cpp reference for the iterator you want to implement, 
        Argument 2: the type of object we are going to iterate over. 
        Argument 3-5: use the default value. 
        ```
    
    5. conversion operator:   ```operator node_itr<const T>() const```
    6. template里边可以进行简单的Type 处理. 比如
      ```cpp
      template<class T, class unqualified_T = std::remove_cv_t<T> >            // specify node_itr<const T> for const_iterator
      ```
    7. destructor 不应该destroy 指向的delete,除非是在erase 里. 因为一个iterator 的消失本身并不代表指向的对象也会消失. 
      8.eg.
      ```cpp 
      template<class T, class unqualified_T = std::remove_cv_t<T> >            // specify node_itr<const T> for const_iterator
      class node_itr:public std::iterator<
        std::bidirectional_iterato
        node<T> >
        {
        public:
            node_itr(node<unqualified_T>* d = 0):data(d){}        //not node_itr& cuz it will be out of scope. but return a new node_itr?? If not, you have to modify data, which means you can never have a const iterator

            T& operator*() const {
          return data->val;
            }

            operator node_itr<const T>() const			
            {
          return node_itr<const T>(data);
            }
        private:
            node<unqualified_T>* data;
        }

          typedef node_itr<T> iterator;
          typedef node_itr<const T> const_iterator;
    ```
    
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
 
 
### const and constant expression -----------------------------------------------
- const  (run-time constant)
	- const in a function is a promise for not changing the value of a variable. 
		```cpp
		void foo(int i); 
		const int j = 1; 
		foo(j);			//error: you're violating the promise to keep foo constant, but use const_cast instead. 
		```
	- **const can be located in read-only memory.**
- An expression (series of operands and operators, that can be evaluated directly) that can be evaluated at compilation time. It can be used as a constant.**Essentially, it's equivalent to copying code**
	- motivation: it's possible for it to be evaluated during compile time or runtime. A pure runtime value is not allowed here. 	 
- So you need to make sure your value needs to be know during compile time, before run time for sure. Otherwise, they are evaluated at runtime. 

- Benefits: you can get more code compiled before run time (ex, int x = 3)!



### Constexpr (compile-time constant)
1. Basics
- constexpr variables must be know at compile time, so it's const, but not all consts are constexpr
  ```cpp
    int i; 
    constexpr auto j = i;     //Error, not known during compile time
    std::array<int, sz> data1;    //error, size not known during compile time. 
    constexpr auto sz = 10;     //Fine
  ```
- **constexpr function is very different from constexpr varibles:** 
  - it can be used during run time as well, if at least one variable is not available during compile time 
	- class with constexpr constructors or functions with constexpr return type
		```c++
			class point{
			public:
				constexpr Point (double x_val = 0, double y_val = 0)noexcept: x(x_val), y(y_val){
				}
				
				constexpr double xValue()const noexcept{
					return x;
				}
			private:
				double x,y;
			}
			
			constexpr Point ret_midpoint(const Point& a, const Point& b) noexcept{
				Point mid((a.Xvalue()+b.xvalue())/2.0, (a.Yvalue()+b.Yvalue())/2.0);
				return mid; 
			}
			
			constexpr auto point = ret_midpoint(a, b); 
		``` 
- **c++11: only one executable statement inside constexpr function! (so use ?: and recursion)** 
    ```cpp
    constexpr int pow(int base unsigned exp) noexcept{return (exp==0?1:base*pow(base, exp-1));}
    ``` 
  - c++14: no restriction on function length. 
- Constexpr function **returns and takes in literal types, built-in and user-defined**
  ```cpp
  class Point{
      constexpr Point(double x, double y) noexcept : x(x), y(y) {}      //OK, because args might be known during compilation. 
      constexpr double getX() const noexcept {return x;}        // because ctor is constexpr, we may declare a constexpr object. Then, we might be able to get X as constexpr as well! 
    }

  int main(){
      constexpr Point p1 (1.0, 2.0);      //We can have constexpr because of the constexpr ctor
    }
  ```
  - **Because Point object can be ```constexpr```, we can use it as an argument, and return type of another constexpr function**
    ```cpp
    constexpr returnPoint(const Point& p1){
        return p1; 
      }

    constexpr Point p1(1.0, 2.0); 
    constexpr auto mid = returnPoint(p1); 
    ```
  - **C++11 has two more restrictions, while C++14 lifted them: **
    - **constexpr functions cannot have void as return type** 
    - **constexpr functions are implicitly const functions.** 
    - E.g, 
      ```cpp
        class Point{
          // Not valid in C++ 11, but valid in C++14. 1. not const member function 2. void as return type
          constexpr void setPoint(double x, double y){x_ = x; y_ = y; }

        }
      ```

2. Cautions
- **```constexpr``` is part of interface. So taking it off is hard** 
- constexpr std::string 不能在compile time compile。 但你可用const char[]
- Functions not available at compile time
	- math libraries' pow, mod functions are not available during compile time. So don't use them!! 
	- std:: cout is also not available during run time!!
            
3. Usage
- situations that require constant expression:
   - integral type
    1. an array bounds
        ```cpp
        const int cn=2;
        std::array<int, cn> a2; 
        ```
    2. enumerator values
    3. case values
    4. bit field sizes (like sizeof)
    5. value template arguments
    6. static member initializers
- "symbolic constants: " constants that are literals. Typically, #define is used, but please don't do that. 
- static_assert() requires constexpr 
	- simple fix: non-type template params, work for integral.  
		```
		template<std::size_t N>	// template non-type params is a compiletime thing. 
		constexpr void f(){
			static_assert(N==42);	 
			}
		```

## Keywords-----------------------------------------------
### Storage Specifiers
- C keywords
  - extern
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

### Misc
- ' (C++14) ```int i = 100'000;```
## non-STL Tool functions -----------------------------------------------
1. static_cast: your compilation will fail, if bool (**has to be available during compile time**) is false (c++ 11)
  ```cpp
    static_assert(1>2, "hehe");   //error: static assertion failed: hehe
  ```
  - Pros: better than ```#error```, because ```static_assert``` happens after pre-processing
## STL functions -----------------------------------------------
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
- accumulate
  ```cpp
  #include <numeric>
  sum = std::accumulate(begin_itr, end_itr, initial_value, lambda(sum, new_num){return something;});
  ```
- max_element
  ```cpp
  #include <algorithm>
  std::max_element(begin_itr, end_itr, policy)
  **注意， 如果vector 自己是空的话，max_element 本身只是返回vec.end(), 但是你要dereference 的话，那么你就会有error！**
  ```

- std::min() 
    ```cpp
    // find min between 2 nums
    #include <algorithm>
    std::min(a,b, [](A& a, B&b){return a.something \<\ b.something}; ); 
    // find min in a list
    std::min({a,b,c...} compare)  // returns the smallest in the initializer list!
    ```
- **在用partition, transform 等时，你的predicate 的argument是\*(itr), 而不是iterator 本身**
- std::transform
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
### Others 
- Classic Literals
  ```cpp
  42    //int
  2.4   //double
  3.2F  //float
  'w'   //char
  32ULL //unsigned long long 
  0xD0  //Hex
  "cd"  //c-style string 
  ```
- ```std::literals```: **No underscores**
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
  - hours:  (C++14)
    - 5h, std::chrono::hours
    - 5min
    - 5s
    - E.g
      ```cpp
      #include<chrono>
      int main(){
        using namespace std::chrono_literals; 
        cout<<1h/30min;       //you'll get 2
      }
      ```
- User Defined Literals: UDL
  ```cpp
  long double operator"" _kg(long double x){return 1000*x;} 
  long double operator"" _g(long double x){return x;} 
  long double weight = 3.6_kg; 
  3.6_kg/2_g; 
  ```
  - only suffix form is supported for UDL (e.g, _kg)
  - UDL is treated as a call to the literal operator ""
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
1. std::for_each(): 给每个ｅｌｅｍｅｎｔ　做东西, 按照顺序来。
    (begin, end, my_func)
2. nth_element: using introsort.

3. std::transform 
    #include <algorithm>    
    (s1.begin(),s1.end(),to_append_iterator,func): 这个时在s1中iterate, 把每个iterator。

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

## System commands-----------------------------------------------
1. exit
- exit() exits the whole program, where return just returns to the caller stack. exit(0) means successful, exit(1) means unsuccessful.

2. X86 uses little endian, some ARM uses big Endian


## C++20 Features -----------------------------------------------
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
   
## Common Error Messages -----------------------------------------------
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

### LEETCODE tricks
1. Do not use memset. 
2. str.substr is powerful.
3. heap overflow means you're trying to access a non-existent arr element.  


