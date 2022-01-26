========================================================================
## Universal Tools for Data Structures 
========================================================================
### iterator 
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

### Common Member functions
0. find: in set, map, you can do set.find(key). However, for vector and list, you need to do #include <algorithm>, std::find(vec.begin(). vec.end(), something), which returns end() if nothing is found.
1. iniliaze using iterator. Many containers (vector, map) can be initialized by another container's iterator.
    do vector<int> b(a.begin(), a.end());       // 【注意】： 不要做 auto b(a.begin(), a.end());
    or use a map's iterator to initialize vector: vector<std::pair<int, Vertex> > a(map.begin(), map.end())

3. std::sort. predicate is asceding order (return a\<\b).
【注意】： 1. it only works with sequential containers. 2.如果你用map， 用vector 来表示。
          2. 可以用 predicate 和 reference wrap 来达到简化memory use 和code length：
                #include <functional>
                std::vector<std::reference_wrapper<type>> vec(type_vec.begin(), type_vec.end());
                vec.front().get().data_member       //when you use member accessor on a reference wrapper, it s operating on the wrapper, not the object being wrapped. So you need get().
          3. 之后，你可以直接用& 来代表一个reference wrapper variable

3. ```erase()``` in ```std::deque```, ```std::vector``` **does not work with reverse_iterator directly! (e.g, rbegin())**
    - use ```rbegin().base()``` which returns the base iterator. 
4. ```std::deque``` and ```std::vector``` have pop_back()

========================================================================
## Simple Data Strucutures 
========================================================================
1. std::pair:
    **Before you use pair: can you use a 2d vector or 2d array?** 
    1. c++ 11 beyond can use std::pair{a,b} to initialize
    2. pair.first, second
    3. simple example:  
      ```cpp

      #include <iostream>
      #include <utility>    // for std::pair
      using namespace std;
      int main()
      {
          int j = 10; 
          std::pair<int, int*> p;  
          p = std::make_pair(j, &j);
          cout<<p.first<<*(p.second)<<endl;
      }
      ```

2. std::tuple
    - Basics: 
        ```cpp
        #include <iostream>
        #include <tuple>
        using namespace std;
        int main()
        {
            auto t = std::make_tuple(1,2);
            int i, j;
            std::tie(i, j) = t;
            cout<<i<<j<<endl;
            i = std::get<0>(t);       // C++14
        }
        ```
    - Trap: 
        ```cpp
        auto return_pair(){
            return std::make_tuple(0, 'D');       // deduced as std::tuple<double, char>; 
        }

        ```
    - tuple length and tuple_cat:
        ```cpp
          #include <iostream>
          #include <tuple>
          template <typename T>
          auto get_tuple_size(T& item){
              return std::tuple_size<T>::value;
          }

          int main()
          {
              auto tp1 = std::make_tuple(1,2);    //C++14
              auto tp2 = std::make_tuple("online", 3);
              auto new_tp = std::tuple_cat(tp1, tp2);
              std::cout<<get_tuple_size(new_tp);    //c++11
              return 0;
          }
        ```
    - ```std::pair -> std::tuple``` native conversion
        ```cpp
        std::pair<int, int> p {1,2}; 
        std::tuple<int, int> tup(p); 
        ```

    - ```std::tie``` constructs a tuple from ```=``` and takes in references to variables as args, and update the refereces. Hence can be used to unpack a tuple. 
        ```cpp
        int i, j; 
        std::tie(i,j) = std::make_tuple(i,j); 
        ```
        - This works because an r-value object can call ```Foo& operator(const Foo& other_foo)```, but not on a built-in type. For built-in types, always lvalues on the left-hand-side of ```=```


3. std::reference_wrapper
    makes a struct copyable, assignable references
    a. since c++ 17, the iterator is the same as S&. otherwise, you have to manually unwrap the reference wrapper
    b. you can directly use it as a reference. 


### String
0. Intro
	- std::string is a typedef alias to ```std::basic_string<char>```
1. regular expressions - replace something
        std::regex e("\\."); 
        string result;
        std::regex_replace (std::back_inserter(result), address.begin(), address.end() ,e,"[.]$2");
        
2. string Basic Operations
	- insert and replace
		```C++
		strng.replace(pos, num_char, "content");        //use ptr. 
        string.append(char)
        string.append(string)
        string.append(char*, size)
		```
	- concatenate int to string
		```cpp
		#include <string>     // std::string, std::to_string
		str+std::to_string(int); //post c++11. 
		```
		cpp is very stringen on this 

	- Compare 2 strings
		```c++
		std::string::compare("another_string") = **0 
		str1.compare(str_1_start_pos, size, str2, str2_start_pos, size); 
		// when two strings are equal!!**. You can also use this to see which string is shorter. 

		//Or
		 s1!=s2 
		```
	- find in string, return ```size_t```
		```c++
		string::find(substr) - returns size_t, position of the first char, or string::npos if nothing is found. 
        str.find("substring", 4);   //4 is the starting pos
		```
    - **!** in C++, ```"a"+"b"``` is not legal, you have to have one string obj first! also, "" is char[], '' is char

    - ```>```, ```<``` will compare strings one char at a time
    - delimit: use ```std::getline```, which reads delim and puts strings in a string.
        ```cpp
        void delimit(const string& str){
            std::stringstream ss; 
            ss<<str; 
            std::string str2; 
            vector<string> ret; 
            while (std::getline(ss, str2, ' '))
                ret.push_back(str2); 

            for (auto s: ret)
                cout<<s<<endl;
        }
        ```

3. Misc
	- std::to_string: to_string(123.56) = "123.56"; 
	- \May stay only in header file. is treated as escape char by default, (\t, \n, etc.) so you need ```\\```
  - Small Value Optimization (SSO)
    - String allocates dynamic memory, which is expensive heap action
    - SSO reserves a fix number of stack space to avoid that. 
    - The compiler does this for you

### char*
- Basic char\* opertations 
	```C++
	 #include<cstring> funcs
	```
	- Initialize a char array ```char arr[]```
	- memcpy (**you need memory allocated, like char[40], or str_ptr = new char[]**)
	- strlen; best way to get length of string. **Not counting Null**
	- char* c = "lol" is deprecated, use const char* c = "lol" instead. 
	- can you pass char arr into char*? 
		- char arr <--> char*, allowed
- Advanced 
	
### Common Mistakes For String 
1. string::substr(pos, length)!! not string::substr(start, end)
	- return a newly constructed string. 
	- if string is shorter, as many as used
### Stringstream
1. stringstream.c_str() returns a **copy of** char*, stringstream.str() returns string. 
    -. Therefore they are temp objects, rvalue. 
2. ss.str("") - sets s as the contents of the stream, discarding any previous contents

========================================================================
## Initializer_List
========================================================================
1. Motivation
    1. c++ 11 invented **initializer_list**, which unifies copy construction with ().
      - = or () both have restrictions. {} is meant to be uniform. 
      - Also called list initalization, or uniform initialization
    2. ```std::initialize_list``` is a **temprorary array of const T**
    3. ```{}``` is neither an expresion, nor a statement, it's for ```auto``` only.
2. Uses
    ```cpp
    #include <initializer_list>
    // 1
    for (auto i : {1,2,3})  cout<<i<<endl; //{} will be automatically converted

    // 2
    void foo(const std::initializer_list<int>& ls){
      std::vector<int> vec;
      vec.insert(vec.end(), ls.begin(), ls.end());
      cout<<ls.size()<<endl;
    }
    ```

3. why list alone doesn't compile? 
      ```cpp
      int main() {
          {1,2,3};
          return 0;
      }
      ```
      - ```{}``` is not an expression, and a braced-init-list may appear on the right-hand side of assignment

4. Most vexing parse is: if anything can be interpreted as a function, it will be. Examples:
    ```cpp
    A a();
    A a(B(x)); // this will be interpreted as a function, returning A object, and takes in type B param called x
    class Foo{
        int i(3);
      }
    ```
  - avoid most vexing parse
    ```cpp
    Foo foo(1);   //You're creating a class
    Bar bar();    //Doesn't compile, because compiler thinks you're calling a funciton, this is called the Most-vexing parse, 
    Bar bar{};    //Avoiding the most-vexing parse!!
    ```

5. Cautions
    1. List initialization doesn't like "narrowing conversions" among built-in types.  This is a design choice
        - narrowing conversions means "not all values of datatype can be stored", such as int to uint8_t
          ```cpp
          // 1
          double x,y; 
          int z{x,y};     //not allowed

          //2
          class Foo{
            ...
            Foo (std::initializer_list<int> l);
          };
          Foo f3{3.0};    //narrow-conversion is prevented, won't compile
          ```
    2. pay attention to auto, which can be deduced into initializer_list. 
    3. **There's a strong preference on ctor with initializer_list**
        - **Most regular cases, without ctor with initializer_list, {} and () calls the same ctor** 
          ```cpp
          #include <initializer_list> 
          class Foo{
            public: 
              Foo(int, bool); 
              Foo(int, double); 
            }

          int main(){
              Foo f{3,true};  //same as Foo f()
            }
          ```
        - Once you add ctor with initializer_list, the compiler will choose the initializer_list ctor. 
          - **Add initializer_list ctor CAREFULLY**. If cannot be used directly, conversions are made
            ```cpp
            class Foo{
                ...
                Foo (std::initializer_list<long double> l );
                operator float(){}
              }

            Foo f1(); 
            Foo f2(f1);     //copy ctor
            Foo f3{f1};     //f1 will convert to float, float convert to long double, then calls default ctor.
            Foo f4{std::move(f1)};    //since operator float does specify & or &&, it can be used to convert to float, then long double, then default ctor
            ```
        - If no coversion is available, then it tries to find another suitable ctor.**Narrowing-conversion is not considered "cannot be converted"** 
        - **Empty initializer_list will call default ctor**    
        - **std::vector is not a great design, as () and {} has very different meanings**
    4. **Exception** The only difference between auto and template is in initializer list (C++11 & 14): auto will be deduced into ```std::initializer_list<int>```, but template won't and gives you an error
      ```cpp
      //ok
      auto a = {1,2,3};
      //compiler error! 
      template <typename T> void templated_fn(T) {}
      templated_fn({1, 2, 3}); // "{1, 2, 3}" is not an expression. It has no type, so T cannot be deduced
      templated_fn<std::vector<int>>({1,2,3});    //this works
      templated_fn<std::initializer_list>({1,2,3});    //this works
      ```
#### Initialization
1. 3 ways to initialize: 
    ```cpp
    int i(27); 
    int i = 27; 
    int i{27}; 
    ```
2. Restrictions:
    - std::atomic doesn't support = 
    - default initialization  of non-static members in class doesn't support ()
        ```cpp
        class Foo{
            int(3);   // doesn't compile
          }; 
        std::atomic<int> i = 3;     //doesn't allow, atomic = invokes copy constructor here, but std::atomic is non-copyable!!
        ```

========================================================================
## Unordered_Map & map 
========================================================================
- Common Basics
  - **Internally, unordered_map and unordered_set are both using hash-table; map and set are using red-black tree. Search, insert, delete are all o(log(N))**
    ```cpp
    #include<unordered_map> // using Hash table under the hood. o(1)
    using std::unordered_map        
    ```
  - An associative container (a key and item), exposes the pair as ```std::```
  - For sets and maps, **if you have a custom data type, (or something like std::tuple), you need to provide a custom hash function.**
    ```cpp
      #include <unordered_set>
      #include <unordered_map>
      #include <tuple>
      #include <functional>

      typedef std::tuple<int, char> nkey_t;

      // Implement a hash functor
      class CustomHash {
      public:
      // Implement a hash function
      std::size_t operator()(const nkey_t& k) const {
          // This could be a bad hash function anyway
          std::size_t h1 = std::hash<int>{}(std::get<0>(k));
          std::size_t h2 = std::hash<char>{}(std::get<1>(k));
          return h1 ^ h2;
      }
      };

      int main() {
          std::unordered_map<nkey_t, std::string, CustomHash> umap;
          std::unordered_set<nkey_t, CustomHash> set;

          nkey_t key{1, 'a'};
          umap[key] = "AAA";
          set.insert(key);
      }
    ```

### std::unordered_map 
1. Basics
    - Initialization: values of types without user ctor will be zero-initalized here. (provided with value). ```++map[idx]```
    - iteration 
    ```cpp
    std::unordered_map<double, double>::const_iterator it= mymap.find(key);
    if (it==mymap.end())    //map::find(key) will return an iterator to the value, or unordered_map::end.
    ```
    - Random access: 
        - at() is safe
        - [] will insert the key with default value, if it's not there yet. 
        ```cpp
        const unordered_map<int, int> z; 
        int val = z.at(5);  //Success!
        int val = z[5];     // Bad, because const doesn't work here!
        ```
   - size: ```mp.size()``` : number of elements
### std::map
- Basics
  - map 的基础是pair
    - map = {{key1,val1},{key2,val2}}; 所以你可以用Map.begin, map.end 来做哦
    - in map, if key doesn't exist, key and item will be initialized using the default initializer. So you can simply do mymap[key]++; even if key is not there!
  - Random Access
    - 【注意】cout 一个map，或是一个pair， 你要cout<<map[i].first<<map[2].second<<endl; //first is key, second is value.
    - same as unordered_map, const map can only work with .at, not []
      ```cpp
      auto current_vertex = this->obstacle_map.vertex_list.at(0);         //必须用at， 因为[]没有const-qualified overloading （即[]会改变map里边的值）。
      ```
  - Iterators
    - access ith value in the map. beg -> second
    - iterate thru all subsequent elements in the map, update max_sub_len if its val is greater too
    - need to use std::advance on map iterators? can't do ```< as in it < map.end() and must do it != map.end() instead?```  TODO
      ```cpp
          #include <iterator>
          std::advance(iterator, distance); 
      ```
- Operations
  - **Find**
    - if you want to find a key, pre C++20 is: map.find(key) != map.end()
  -  Insertion
    - ```map.insert()```: **if key already exists, the element won't be inserted.** Return iterator to an iterator. 
      ```cpp
      a. myrecipe.insert (mypantry.begin(), mypantry.end());  // range insertion
      b. myrecipe.insert ( {{"sugar",0.8},{"salt",0.1}} );    // initializer list insertion
      c. myrecipe.emplace("sugar", 0.8);       // construct the object in place, and no copy is involved like in insert. "emplace" means "creating at the back". Effectively it's the same as insert. 
      d. myrecipe["sugar"] = 0.8;     // **this is going to replace the value of the key anyways, different than insert**
      ```
  - **Erase**  to get rid of a pair. map.erase(iterator) or map.erase(it1, it2), or map.erase(key); returns size that has been erased if erase by key
    - map erase a non-exisitent key? A: that's perfectly fine. You will get zero as output
  - map::size() vs map::count(): 
    - **Size** how many keys in the map: map.size(); 
    - **count**- map::erase() returns size_type. If element not found, returns 0. Else, returns 1. 
    - No two element has equivalent keys. When you type in the keys, they can be equivalent thru comparators. 
  - Thread safe for reading and modifying


- Theory
  - map was implemented only based on red-black tree, unordered map & set is hash-table
access a map element in const member function:
  - map is implemented using self-balancing tree. It is red-black tree, where **self-balancing** will take O(1)! Insertion and deletion will be O(logn). 

- self-balancing tree: 
  1. there're only black and red
  2. root needs to be black 
  3. the "black depth" is the same on each branch (black depth: number of blacks from root to leaf)
  4. new insertion is always red
  5. null leaf nodes always black. 
  6. No 2 consecutive red nodes, but 2 consecutive black nodes are legit. 
                            
========================================================================
## Set & Tuple
========================================================================
### unordered_set
0. ```#include <unordered_set>     //using hash table```  
1. operations: 
    a. insert 
        std::unordered_set<double>::const_iterator it = myset.insert(element);
            //return an iterator to the element. (newly added or already existent)
        or 
        myset.insert(beg, end); 
    b. find 
        myset.find(something)

### Tuple 
1. get elements from ```tuple```
    ```cpp
    double gpa;
    char grade;
    std::string name;
    std::tie(gpa, grade, name) = std::make_tuple(3.8, 'A', "张三");
    ```

### ```std::multiset``` and ```std::multimap```
1. Basics 
    - allows multiple instances
    - ordered, **naturally ascending**. To get a descending map: 
        ```cpp
        std::multimap<int, string, std::greater<int>> mp; 
        ```
    - ```mp.begin()``` returns the first element 
    - can erase more than 1 element by providing start and end iterator
        ```cpp
        mp.erase(mp.begin(), mp.end())
        // erasing (mp.rend()) will cause problems
        mp.erase(std::prev(mp.end()))
        ```
    - e.g 
        ```cpp
        #include <set>
        multiset<int> s; 
        s.insert(12); 
        s.insert*(10); 
        s.insert*(10); 
        s.insert*(2); 

        //ascending order
        for(auto it = s.begin(); it != s.end(); it++){
          cout << *it <<endl; 
        }

        auto it1 = s.find(90); 
        auto it2 = s.find(10); 
        s.erase(it1, it2); 
        ```

2. multimap: multiple elements can have the same key, always sorted
    - because of this, there's no array index operator ```[]```  
    - so you also  **have to use insert**
   

========================================================================
## array 
========================================================================
  - why not vector? 
    1. ```std::array``` has fixed size, where ```vector``` is dynamically allocating stuff. 
    2. **vector DOES NOT AUTOMATICALLY return unused space**
      ```cpp
      vec.clear(); 
      cout<<vec.capacity()<<endl;     // this still returns a large number
      vec.shrink_to_fit();            // this will return the unused memory back to OS
      ```
  - why not ``` traditional array```? 
    1. This is a proper object. 
      ```cpp
        void foo(int *p, int len){}
        std::array<int, 4> arr = {1,2,3,4}; 
        foo(arr, arr.size());       //illegal, cuz arr does not decade into int*
        foo(&arr[0], arr.size());   //This is legal
        foo(arr.data(), arr.size());    // also legal
      ```
    2. Has proper member functions: 
      ```cpp
        std::array<int, 4> arr = {1,2,3,4}; 
        arr.empty(); 
        arr.size(); 

        for(auto &i : array){}

        //sort, 
        std::sort(arr.begin(), arr.end(), [](int a, int b){return b < a; }); 
      ```
  - quirks: 
    ```cpp
      constexpr len = 3; 
      std::array<int, len> arr = {1,2,3};     // must have constexpr length
    ```
  - ```std::forward_list```
    1. singly-linked list, more memory efficient than ```std::list```
    2. **The only container that does NOT have .size()**
    3. ofc, no bi-directional access
- ```sort``` naturally makes ascending arr
  - predicate tells whether the first arg passed should go before the second passed arg, e,g ```[](int a, int b){return b < a; } //makes the second element go first, resulting in a descending arr```

        
========================================================================
## std::list
========================================================================
1. list::splice: inserting one list into another list
    ```cpp
    // ls2 is needed so elements will be removed. 
    ls.splice(ls.end(), ls2, ls2.begin());    //Trap: this only moves single element ls2.begin() to list. 
    ls.splice(ls.end(), ls2);       //move the entire ls2 here
    ls.splice(ls.end(), ls2, ls2.begin(), ls2.end());     // insert ls2 at the endl

    //NOTE: 
    ls.splice(ls.begin(), ls2, ls2.begin(), ls2.end())    // make ls2.begin() AT ls.begin()
    ```
    - two threads splicing at the same time guess is fine, but iterating through them will cause a race condition.
2. ```list.begin()``` is a **bi-directional iterator**, only supports ```++a```, not ```a+n```
    - **good thing about this bi-directional iterator is IT POINT TO THE SAME LOCATION in the container.**


========================================================================
## Vector 
========================================================================
1. vector::front, vector::back() returns reference
    - vector.front() vs vector.begin(): vector.front() gives you direct reference, while vector.begin() gives you an iterator. 

2. Cautions
  1. Before you use vector: Do you need push_back, erase, etc? If not, you can use an array array?
    ```cpp
    #include <cstring>
    int arr[100]; 
    memset(arr, 0, sizeof(arr));            //I tripped here before: it must be sizeof(arr), as this is the number of bytes you need
    ``` 

3. ptr to the raw array of vector: 
  ```cpp
  vec.data();
  ```

4. Constructors
  1. ```std::vector<T>(size)``` for default construction.


#### Simple Operations
1. Push_back 同样的push_back， vector 要比list 复制的次数多，因为vector 的push_back 需要不停dynamically allocate memory. 但是list 比vector 加的要慢？？？ 是的，因为vector 更compact。
    - **push_back needs an assignment cosntructor.** and if you have a reference data member, then you need to define your own assignment operator.  

2. **std::remove vs vector::erase** In many applications, remove is faster than erase, since remove will do logical delete valid elements in a specified range, then move other elements up. Erase will physically deallocate those elements' memory. 
    - erase an element during iteration: 因为erase（）会invalidate最后一个element 之后的iterator，不过，同时erase(item)会return一个item之后的iterator。 如果你真的想在vector 里边用erase， 因为erase() 一个element 后这个element被提前了， 你可以： 
	```cpp
	for (auto it = vector.begin(); it!= vector.end();){
	    if(...){
	        vector.erase(it);
	    }
	    else{
	        ++it; 
	    }
	}
	```
	- remove-erase idiom
	v.erase(std::remove(v.begin(), v.end(), item), v.end()); 

3. Construct
    - array to vector: vector<double> v(arr,arr+size) 从第一个到One past last element。 因为这实际上是copy. 
    ```cpp
    int a[] = {0,1,2,3};
    vector<int> b (a, a+4);     // a+4 is like .end() in a[]
    ```
    - Initializing a double vector: 
        1. ```vector<vector<double> > y_list = {{0,0,1,1,0}, {0, 0, 1,0}};```
        2. ```vector<vector<double> > y_list(1,2) might not work? Answer: (this will be one 2 in the array!)```
    - efficient way to reserve spots for n elements, without initialization ```vec.reserve(n)```
        1. vector.reserve(), not initialized?
            - Before memory allocation, each object needs to find an address large enough in the address space.
            - ```vector.reserve()``` simply reserve in address space, but not allocating memory

    - Initialize a 2d vector. You need the full vector<bool>() signature because you're directly calling the constructor. 
    ```cpp
            vector<vector<bool>> visited_table(1, vector<bool>(2, false));
    ```
    - Initialize using ternary  
        1. an array
        You cannot initialize an array using ternary itself. Use a proper if else statement. 
        Below is wrong:n 
        ```cpp
        int c_inc[] = (r_inc == 0)? (int[2]){-1, 1}: (int[1]){0};
        ```
       This is wrong because ternary needs an expression (6+7 is an expression, a= 6+7 can be executed, hence it's a statement)
       but initializer list is neither an expression nor a statement. 
       **Instead, you can use a compound literal, which is just for initializing a temprorary struct using initializer list**
       eg., (const char []){"abc"}
       
        ```cpp
        int c_inc[] = (r_inc == 0)? (int[2]){-1, 1}: (int[1]){0};
        ```
        Because ternary will return the address of a temprorary arrayerase
       
    - How to construct vector from map
       ```cpp
        std::vector<std::string> routes; 
        routes.reserve(callback_query_map_.size()); 
        std::for_each(callback_query_map_.begin(), callback_query_map_.end(), 
            [&routes](const auto& pair){routes.emplace_back(pair.first)}); 
        web_server_ptr_ = std::move(std::make_unique<util::Webserver>( "Server", port_, routes, callback));
       ``` 
    - ```vector::assignment(size_t, val)```: will replace the current content with the new one. 

5. emplace_back vs push_back:
  - for rvalue references, push_back constructs a temporary object first, then move the object into vector. Or, you can do push_back(single_argument). But for emplace_back(arguments), you can just pass in arguments. 
  - emplace_back does not create temporary object, instead it will construct the object right in the vector. Hence it's better. Therefore, you should always use emplace_back. 
    ```cpp
    std::vector<T> emplace_back(Arg&& ...) this is a **universal reference** 
    std::vector<T> push_back(T&& ) this looks like a universal reference, but actually a rvalue reference (no type deduction).  
    ```
  - Another difference is emplace_back can work with more than 1 args, while vector can work with only one. 
    ```cpp
      vec.push_back( 901 , “Doer” ) ; //Error!!
      vec.emplace_back( 41 , “Shanks” ) ; //work fine
    ```
  - emplace is well supported by STL containers
    - push_back = emplace_back
    - push_front = emplace_front
    - insert = emplace (this is used by node-based containers (except std::forward_list), which comrise the majority of the STL containers)
      - non-node-based containers are: vector, deque, string 
      - ```std::vector``` also has this

    - emplace_after(std::forward_list)
    - emplace_hint (associative containers such as map and set)
      - unordered_associative containers are not associative containers (which must have order)
  - emplace_back theory: 
    - Main mnotivation is to **avoid creating and destroying temp obj**
    - Its ability to take in args only means you don't have to contruct a temp obj yourself (like push_back)
    - **It can do everything insertion can**
  - In a few cases, you're sure that emplace_back is better than push_back: 
    1. Args will be used to construct, not for assignment
      - if args are used for construction, then the obj is constructed right on the spot
      - If used for assignment, the compiler creates a temp obj, then move it to the already existing place
        ```cpp
        std::vector<int>vs = {1,2,3}; 
        vs.emplace(vs.begin(), 1);    // that place already exists. 
        ```
  - In a few cases, emplace_back might be worse than push_back
    1. Container going to reject the new value as a duplicate (e.g, ```std::unorderede_map```)
      ```cpp
      std::unordered_set<std::string> s {"haha"}; 
      s.emplace("haha");     //a temp will be created for duplicate comparison. 
      ```
    2. You have to create a ptr and allocate the memory as part of contructing the obj
      ```cpp
      std::list<std::shared_ptr<Widget>> ptrs; 
      void customDeleter(Widget*) dl;
      ptrs.emplace_back(new Widget, dl);    // new Widget's ptr will be perfect-forwarded to the ptrs, allocate memory for itself. If exception occurs, there'd be memory leak!
      ptrs.push_back(std::shared_ptr<Widget>(new Widget, dl));  //no memory leak, because you're creating shared_ptr first, which will take care of it. 
      ptrs.push_back({new Widget, dl}); 
      ```
    3. There're edge cases in an object's "direct initialization"
      - direct initialziation uses () or {} ```obj(args); or obj{args}```
      - copy initialization uses = for contruction. 
      - direct initialization works with explicit, but copy initialization doesn't 
      ```cpp
      regex{
          explicit regex(char*);  // direct initialization permits this
      }
      std::regex rx = nullptr;    //won't compile, as = is copy initialization
      regexes.push_back(nullptr);     // won't compile, because vector::push_back uses copy initialization
      regexes.emplace_back(nullptr)   //compiles, since vector::emplace_back() uses direct initialization
      // But we might get undefined behavior
      ```
    
6. std::copy on vector - reserve space because back_inserter calls push_back and resize the vector
    ```c++
     std::back_inserter(v.begin(), v.end(), std::back_inserter(new_v)); 
    ```
7. clear: vector.clear(); 

8. insert: ```vec.insert(iterator_pos, val);``` 

9. [] does not check bounds, since **You don't pay for what you don't use**

10. reverse a vector: 
    ```std::reverse(vec.begin(), vec.end())```

11. Check if a vector has distinct elements: 
    ```cpp
    bool is_distinct(vector<int> vec){
        unordered_set<int> s; 
        for (auto i: vec)
            s.insert(i); 
        if (s.size() == vec.size()) return True; 
        else return False; 
    }
    ```

========================================================================
## Stack Queue Deque List Priority_Queue 
========================================================================
### Stack
1. Basic Example 
    ```cpp
    std::stack <int> stack
    stack.push_back()
    stack.pop_back()
    ```

### std::queue
1. this is implemented on top of another STL container, hence called "container adaptor". 
the functionalities are very basic: 
    1. size()
    2. emplace(), push(c), pop()
    3. front(), back()
    4. queue.empty()
    5. queue.swap(another_queue)    //swap their contents. 
 
### std::dequeue
1. Pros: 
   - deque provides efficient push_back, push_front, pop_back(), and pop_front(). 
   - deque has all basic functionalities as vector. 
2. cons: 
   - .at() indexing is not as efficient, as deque does not have a contiguous memory. 
   - if you do not have the pros, use std::vector.  
 
3. This is double ended queue, where 
    1. Elements can be added/deleted at the front and the back
    2. **You can have random access like a vector**
    3. Contiguous memory may not available.

4. Implementation
    1. This is a linked list of array, where new elements are stored in these arrays. when arrays are full, you allocate more memory and insert them in the linked list. 

5. Usage
    1. you can do deque.insert(iterator, value). iterator can be dq.end(), since insert will put the element right at that spot and shift everything behind. 

### List
1. push_back()
2. erase(iterator)  or erase(it1, it2) to delete a range of iterators
    return: iterator points to the next item.    
3. **list::remove(val), this is different than vector::remove()**. this removes an element by value. 
 
### Priority_Queue
1. ```std::priority_queue```: like managing a heap, but without accidentally mess up the ordering. 
2. ```std::greater<T>``` will cause the smallest element to be on top
    ```c++
    int main()
    {
      // pq is a "container adapter", i.e., on top of an existing container like std::vector or deque
      // allows duplicates, which is like std::multiset
      // O(log(n)) Internally this is a heap
      // Good explanation: http://pages.cs.wisc.edu/~vernon/cs367/notes/11.PRIORITY-Q.html
      std::priority_queue<int, std::vector<int>> pq; // by default, top of the pq is the greatest
      
      std::vector<int> vec = {24, 3, 15, 26, 38}; 
      for (unsigned int i = 0; i < vec.size(); ++i) {
        pq.push(vec.at(i)); 
      }

      while (!pq.empty()){
        cout<<pq.top()<<endl; 
        pq.pop(); 
      }
    }
    ```

========================================================================
## Function & functors 
========================================================================
1. std::transform needs a unary function. You're fine with 
```cpp
int increment(int a){return ++a}; 
std::transform(arr, arr+n, arr, increment);     //go thru all elements in arr, increment them, and store them back to arr. 
```

2. A functor is an object that acts like a function, using the overloaded operator(). 
``` cpp
struct greaters{
    greaters(){}
    operator()(int a, int b){return a > b;}
}

struct increment{
private: 
int a
public:    
    increment(int a){a = a;}
    operator()(int b){return b+a}
}

std::transform(arr, arr+n, arr, increment(a));      //equivalent to calling increment(a) first. 
std::make_heap(arr, arr+n, greaters());         //calls constructor first, then inside the function, it will call the overloaded(). 
```

========================================================================
## Advanced Data Structures 
========================================================================
1. Represent a graph: use an adjacency matrix, implemented by sparcematrices in armadillo
    Armadillo: ease of use, beats eigen. 
    
    
2. key to prerformace: 1. closeness in memory  2. lack of conditional statements  
hash table spreads

   
3. copying is not a huge deal until you're super concerned 

4. sometimes, when you have complicated referencing issues, you can store data in lists and let objects find a way to index them. 

5. queues, locks for multi-threading 
Don't start with multi-threading.  



### Trees
### Binary Search Tree
1. Implementation summary 
    ```cpp
    ///\brief: This is a basic binary tree. Time complexity for traversing and insertion: log(n): 2^0+ 2^1 + 2^2 + 2^n
    /// Summary: 1. basic structure: the simple way is to just use a node and externally keep track of it, instead of having a node class and tree class.
    ///         【经验】2. Question: when a function goes out of scope, new pointer is still valid?? Answer: this is a huge trait of new: memory allocated by new will only deallocated by programmer or when the program terminates!!
    ///         【经验】 **3. for Insert's recursion, it is easier to pass in the pointer externally than managing the child's pointer in the current function.
    ///             So, when doing recursion, we want to only worry about the current node's status
    ///         【注意】4. print- becareful with printing sequence. You print left, then middle, then right
    ```

### Binary Heap
1. every node has two nodes, perfect shape. If the root is the max of all numbers, it's called a max heap. 
2. because the heap has this beautiful structure, you can use an array to store all its elements. 
3. When you insert, you put an element at the end of the array, compare with its parents, then move up based on the sorting criteria
4. After you take out the root, you: 
    a. put the last leaf to the root
    b. "heapify" the heap: 
        i. compare the last leaf with the two child leaves
        ii. move the leaf node down the tree
5. time complexity: o(1)to find max, o(lg n) for deleting a node, insertion
6. in python, you do heapq.heappop(H), which will pop the first element, then move the last element down the tree, and this takes o(logn) time. This is equivalent to the priority_queue::pop. Therefore, the c++ and python implementations for popping the first element are the same. 
7. However, the main challenge is when we update the cost of a heap element, we cannot efficiently move the modified heap element up or down. std::priority_queue does not support that, std::make_heap will take O(n) no matter what your queue is like 
8. otherwise, find min of the vector every time, which is o(n) every time. 
9. C++ sample code with std::make_heap for minimum heap, so you have more flexibility to modify nodes!
```cpp

            #include <algorithm>
            struct node{
                double cost; 
                int id; 
                node (double cost, int id):cost(cost), id(id){}
              };

            // min heap
            struct greaters{        //【注意】： std::greaters 重名
                bool operator()(const node& a,const node& b) const{ 
                return a.cost > b.cost; }
            };

            int main()
            {
                node n1(30, 1);    
                node n2(40, 2);    
                node n3(50, 3);    
                node n4(60, 4);    
                node n5(70, 5);    

                vector<node> vec{n1, n2, n3, n4, n5}; 
                make_heap(vec.begin(), vec.end(), greaters()); 
                while (vec.size()>0){
                    cout<<vec.front().id<<" "; 
                    pop_heap(vec.begin(), vec.end(), greaters());       // pop_heap()之后， 这还是个heap！，所以你就不用make heap 了。 
                    vec.pop_back();         //  【注意】你需要pop_back， 因为pop_heap 不会自动把最后一个给弄出去！

               // 注意， 只要当前的是heap，那么你可以push_heap 来接着构建heap
               a.push_back(1);
               push_heap(a.begin(), a.end()); 
                    
                }
                return 0;
            }

 ```

========================================================================
## KD Tree
========================================================================
1. It's partitioning 2D space. So can skip some parts of the tree in Knn 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143667430-b07453dc-a283-445e-bab3-ad925b41acfe.JPEG" height="300" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143667431-670d2d4e-5aa7-41f3-a3e5-c8b48fd945d3.JPEG" height="400" width="width"/>
    </p>

## Common Mistakes
### General
1. erase: 
    ```
    list: list::erase()
    =====
    vector
    deque: vector.erase(std::remove(vec.begin(), vec.end(), 3))
    =====
    map.erase(key)
    multimap
    multiset
    set
    ```

### Math
1. ```%``` is remainder, not modulo. ```-5 mod 3 = 1```, ```-5 % 3 = -2```. % always the same sign as the divisor, ```mod``` same sign as the dividend
2. int range is ```-2^31 <= n <= 2^31 -1```: ```-int(min) = -(-21....48)```, not representable in int.

### vector
1. max of vector: std::max_element(vec.begin(), vec.end())
2. referencing ```auto itr = sum.back().end();``` gives seg fault, or heap buffer flow
3.  ```return a:x * c```: ```:``` precedes *. 
6. ```std::find(itr, itr2, num)```. Map: ```map.find(key)```

### queue, deque
1. ```queue::pop()```, ```queue::push()```
    - ```queue::top()```
2. ```deque::pop_front()```, ```deque::pop_back()```, ```deque::push_front()```
    - ```dequeue::front()```, ```deque::back()```

