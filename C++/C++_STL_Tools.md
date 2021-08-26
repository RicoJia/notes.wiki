========================================================================
## Arithmatic
========================================================================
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

========================================================================
## Algorithm
========================================================================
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

6. ```std::swap()``` in algorithm

7. For each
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
8. ```std::find_if```
    ```cpp
    std::vector<int>::iterator it = std::find_if(vec.begin(), vec.end(), if_true); 
    ```
========================================================================
## Iterator
========================================================================
1. std::advance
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

2. reminder: for(auto i: map) returns a ```std::pair```, not iterator! If returning iterator, then you need ```*it```. 
========================================================================
## chrono
========================================================================
1. get python's ```time.time()```: seconds from epoch in double
    ```cpp
    std::chrono::duration_cast<std::chrono::microseconds>(now.time_since_epoch()).count() / 1000000.0;
    ```
2. chrono: get time in double: 
    ```cpp
    duration<double> time_stamp = system_clock::now().time_since_epoch(); 
    payload["timestamp"] = time_stamp.count(); 
    ```

========================================================================
## Literals 
========================================================================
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

