## Comp Sci Basics
- Endianess
	- Origin: Gulliver's Travels（格列夫游记）whether should we put the large digits to high bits or low bits in a register: 
	```c
	int 123 -> 1-2-3 or 3-2-1? 
	```
- Style
  - contains: Author, Purpose, Usage, References, 
  - You spend more than half of your time maintaining your code, so be clear
  - OOP, structured programming, goto-less programming.... These are "cults"

## Pointers
- Misc
    - pointers are also called callbacks
- sizeof
	- sizeof(ptr) gives the number of bytes of each datatype
	- pointer arithmatics
	```c
	int *p = arr + 2; //second element of the array
	p - 2		//returns 2. 
	
	```	
- Null pointer (C and C++)
    - (int*)0 is a **constant expression whose value is a null pointer**
    - 0 or (void*)0 in C are **null pointer constant.**
		- Null pointer constant can be assigned to any data type lvalue, but the constant expression with a null pointer can only be assigined to compatible types. 
	- NULL is a macro
    ```C
    long *a = 0;           // ok, 0 is a null pointer constant
    long *b = (long *)0;   // ok, (long *)0 is a null pointer with appropriate type
    long *c = (void *)0;   // ok in C, invalid conversion in C++
    long *d = (int *)0;    // invalid conversion in both C and C++, long and int, different types!!
    ```
- Void Pointers
    - Motivation: **void pointer can hold address of any type of pointer.** However, they must be used after type-casting
        ```c
        int a = 1; 
        void* ptr = &a; 
        printf("this is an interger: %d", *ptr);  // this doesn't work
        printf("this is an interger: %d", *((int* )ptr));  // this does work
        double b = 1.0; 
        ptr = &b; 
        printf("this is a double: %f", *((double* )ptr)); 
        ``` 
    - Malloc, Calloc
        ```c
        #include <stdlib.h>
        int* x = malloc(sizeof(int)*5); //array of 5 elements, but won't compile in C++. Malloc returns void*
        int* x = (int*) malloc(sizeof(int)*5);
        ```
    - Limitations
        - pointer arithmatic is not possible because we don't know its concrete size. 
        - Cannot be dereferenced
    - Uses
        - Even though you can't dereference void*, you can still access its members directly
        ```c
        typedef struct student {
        int id; 
        }student;
        student* student_1;
          
        void* data = student_1;  
        data -> id;
        ```
- Function pointers
    - Basics
    ```c
    void (*fun_ptr)(int) = &FUNC; //we need () for *fun_ptr, else it will become a function
    void (*fun_ptr)(int) = FUNC;  //also works
    void (*fun_ptr[])(int) = {func_1, func2};
    ```    
    - No need to allocate/deallocate function pointer.     
    - ```void*``` is used for **generic programming** in C. It can provide a callback signature to upper level applications, 
    to avoid code redundancy. This is called "responsibility delegation" 
        - The key is **library functions should take in void\*, and returns void\*, the application should use type cast for specific applications**  
    ```c
    //app.c
    #include <stdlib.h>   //qsort
    int compare(const void* a, const void* b){
        return (*(int*) a - *(int*) b);   //of course you need type casting
    }
    int main(){
        int arr[] = {1,2,3};
        int n = sizeof(arr)/sizeof(arr[0]); 
        qsort(arr, n, sizeof(int), compare);  //generic programming
    }
    ```    
## Keywords
- Static 
    - Purpose: limits a function only in the current file scope. 
- volatile: value can be changed without any code of yours changing it. anytime. 
  - So optimization is omitted. 
    - such as if two values are stored in a row, the compiler must store the values twice, instead of once. 
      ```cpp
      i = 2; 
      i = i; // must store twice
      ```
### Operators
- assignment
  - ```=``` 
    - returns the lhs value after evaluation
      ```cpp
      (a = b); //return a; 

      // Expert Example 
      while ('\n' != (*p++ = *q++)); 
      // quivaluent to 
      *p = *q; 
      ++p; 
      ++q; 
      while ('\n' != *p){
        *p = *q; 
        ++p; 
        ++q; 
      }
      ```
  
## Data types
### char
- print string: 
``` c
char string[] = "1 233"; 
printf("%s", string);
```
- ```strcmp(char*, char*)```
    - <string.h>
    - return 0 if 2 strings are identical, else, return > 0 or < 0 for the first different chars chars 
- ```strncmp(char*, char*, size_t)```
    - pretty much the same as strcmp, but we just look at a portion of the string. 
- Advanced: 
	- char [] is allocated on stack, while ```char* str="something"``` stores the address of the first char of the string literal (so read-only) in char*. Therefore, dereferencing char* doesn't give you the char array. Instead you should use char**
		```cpp
			void getStr(char** str){
						*str = "GFG"; 
			}
				
			int main()
			{
				char* str = "lol"; 
				getStr(&str); 
				cout<<str; 
			}
		```
		- char[] arr = "SOMETHING" is actually modifiable, contrast to char*
	- char*str = "something", "something" is a **string literal**, which is also in **read-only** memory. 
		- so *str = 'a'; will fail, since it points to read-only memory. 
		- You may succeed with 
			```
			char str[] = "something"; 
			str[1] = 'a';		// C++ is lenient, and let you pass in the address as non-const*
			```
		- **The best way is to use strcpy**
			```c
			strcpy(str, "this is a test"); 
			```
	- Passing char* out of a function is safe, but char[] is not, since it's on stack
		```c
			char* getStr(){
					char* str = "GFG"; 
					return str;		//Safe
				}
			char* getStr2(){
					char str[] = "GFG"; 
					return str;		//not safe. 
				}
		```
### int
- printf("%u") is to print unsigned int
  - For int types, 
    ```c
    printf("%8u", i);    //if i shorter than 8 chars, the front will be padded with blank; else, it won't be trucated
    printf("%08u", i);    // pad 0 if there's not enough 0
    printf("%8.10u", i);    //10 chars will be printed no matter what. 0 will be padded. Nothing will be truncated 
    ```
  - For float types, 
    ```c
    printf("%4.2f", 32.145);    //get 32.15
    ```
  - combine two bytes into one
    ```cpp
    uint16_t value = (highByte << 8) | lowByte; 
    ```
  - on most windows, int is 16 bits, but on POSIX, 32 bits. 
### bool
- bool wasn't reserved prior to C99, _Bool was. 
  - Include ```<stdbool.h>```, and you can use bool, true, false, they're macros there.

   
### Union
- Basics
	- can be thought of as a "multi-purpose variable". A union can have multiple members, but only one member can have a value at the same time.
		- The other ones don't really have values (garbage value), 
		- But vars of the same type will be altered too
	- These variables have the same memory location.
	- The size of the variable is the largest member. 
	- E.g, 
		```c
		union Test{
				int x,y;	//the size is 4 bytes, since int is the largest type here. 
				char z; 
			}; 
		int main(){
			union Test t; 
			t.x = 4;		//This will make y 4 as well, but z is garbage
			t.z = '3';	//x,y will have invalid values, z=3. 
			t.y = 100;	//now x will be 100 as well. 
			union Test t2  = {2,4,'a'};			//only the first member gets initialized to 2. 
			}
		```
	- Uses: 
		- Use union when you just need one var at a time. 
### Struct 
- Basics
    ```c
      typedef struct node{
          struct node* prev_;     // You need struct, struct is not fully declared until it gets defined.     
      }node;
    ```
- Cautions
	- typedef name and the struct tags are slightly different: this is an old convention, where typedef and the struct names are different.  
 
## Memory Management
- Malloc vs Calloc
    - Difference: 
        - Malloc only allocates memory block, no initialization. Calloc allocates memory block with initialization
        - Interface is different  
          ```c
              int* arr1 = (int*) malloc(5 * sizeof(int));     //preferred over calloc because it's faster
              memset(arr, 0, 5);      //initialize using memset. 
              int* arr2 = (int*) calloc(5, sizeof(int));      // interface is different, also, it initializes 0 to it
              free(arr1); 
              free(arr2); 
          ```
    - Similarities: 
        - Both return void*/NULL, **but can you don't need to cast them explicitly.** 
        - Need Free()

- Object created by malloc are in consecutive memory
	```c
	typedef struct Obj{
		char name[80]
		unsigned int salary
		}Obj; 
	```	

- Free
    - used on malloc, calloc. 
    - Good practice is to use it in the same function as malloc, calloc. In C++, RAII is a great standard to follow
    - You can't see if a pointer has been freed, but ppl usually do ```ptr=NULL```
   
- memory manipulation
   ```c
   #include <string.h>
   memset(void* dest, int c, size_t n);
   void* memcpy(void* to, const void* from, size_t size); 
   ```
## Functions
### Weak Functions
- Basics: 
  - It's allows user defined function **with the same name**, like overloading. 
  - You define your function without ```__weak``` and your function will alwasy be taken
  ```c
  // E.g 1
  void USART1_IRQHandler (void) __attribute__ ((weak, alias("Default_Handler")));
  void Default_Handler(void) { while(1); }
  void USART1_IRQHandler(){ ...  }
  // E.g 2
  __weak void HAL_UART_RxCpltCallback(UART_HandleTypeDef *huart)
  {
    /* NOTE: This function Should not be modified, when the callback is needed,
         the HAL_UART_RxCpltCallback could be implemented in the user  file
    */
  }
  void HAL_UART_RxCpltCallback(UART_HandleTypeDef *huart){}
  ```

## Common Errors
- type don't match (with delctype...): (no return type, ooops)
- this pointer: not available in constructor? (yes, use it on intialized items. derived class members, nope.)
-  ```std::function``` needs this pointer? No, we can simply do if (!function_ptr) 	
- std::bad_alloc 
  - For emplace_back, If reallocation fails bad_alloc exception is thrown.
  - check if the list itself is valid. if there's type casting, vec.size() doesn't really solve the problem
