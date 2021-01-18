# C_Basics

## Compilation and Linking
- Basic workflow
    ```shell script
      gcc -c lib.c -o lib.o   #-c means compile. -o means output. object files contain machine instructions, not human readable. 
      gcc -g -c app.c -o app.o  #-g means gdb flags
      gcc -g app.o lib.o -o exe   #linking all object files and creating an executable 
    ```
    - we use gcc to compile
    - only .cpp or .c are compilation units. 
## Pointers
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