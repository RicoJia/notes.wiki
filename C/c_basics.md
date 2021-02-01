## Comp Sci Basics
- Endianess
	- Origin: Gulliver's Travels（格列夫游记）whether should we put the large digits to high bits or low bits in a register: 
	```c
	int 123 -> 1-2-3 or 3-2-1? 
	```
## Pointers
- Misc
    - pointers are also called callbacks
- sizeof
	- sizeof(ptr) gives the size (number of elements) of the Pointer
	- pointer arithmatics
	```c
	int *p = arr + 2; //second element of the array
	p - 2		//returns 2. 
	
	```	
- Null pointer (C and C++)
    - (int*)0 is a **constant expression whose value is a null pointer**
    - 0 or (void*)0 in C are **null pointer constant.**
    - Null pointer constant can be assigned to any data type lvalue, but the constant expression with a null pointer can only be assigined to compatible types. 
    ```C
    long *a = 0;           // ok, 0 is a null pointer constant
    long *b = (long *)0;   // ok, (long *)0 is a null pointer with appropriate type
    long *c = (void *)0;   // ok in C, invalid conversion in C++
    long *d = (int *)0;    // invalid conversion in both C and C++, long and int, different types!!
    ```
	- NULL is a macro
       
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
    - void* is used for **generic programming** in C. It can provide a callback signature to upper level applications, 
    to avoid code redundancy. This is called "responsibility delegation" 
        - The key is **library functions should takes in void\*, and returns void\*, the application should use type cast for specific 
        applications**  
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
### int
- printf("%u") is to print unsigned int
    
## Struct 
- Basics
    ```c
      typedef struct node{
          struct node* prev_;     // You need struct, struct is not fully declared until it gets defined.     
      }node;
    ```
 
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
        - Both return void*/NULL 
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
   

