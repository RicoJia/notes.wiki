## Basics
- Motivations: 
 - Linked List, stacks, are customized and stored in each companie's code base. 
 - A library contain: 1. reusable functions, 2. expandable macros 3. constants. E.g, Djikstra needs heap library and graph.     
    
## Compilation and Linking
### Basic Compilation workflow
    ```shell script
      gcc -c lib.c -o lib.o   #-c means compile. -o means output. object files contain machine instructions, not human readable. 
      gcc -g -c app.c -o app.o  #-g means gdb flags
      gcc -g app.o lib.o -o exe   #linking all object files and creating an executable 
    ```
- We use gcc to compile
- Only .cpp or .c are compilation units. 
- Compilation is to create object files. Creation of executable is called linking 
    
### Pre-processing Directives (everything before compilation)
- ```# ``` means preprocessing directives: 
    - ```#include```
        - Everything in .h will be copied to the source file
    - ```#define```
        - Used for macros, like ```#define square(x)(x*x)```
- Pre-processing is just text substitution, happens in source file (not in header file) 
    - **copy header files to src -> copy macros -> expand all macros -> final compilation unit (ready for compilation)**   
    - You can manually perform manual pre-processing and get the final compilation unit by ```gcc -E SRC -o OUT.i```  
- The purpose of pre-processing directives is to help us avoid duplicate header inclusions
    - Duplicate header inclusion: header_A includes header_B, in src you include header_A and header_B at the same time. 
- Types of pre-processing directives: 
    - ```#define```: substitues a pre-processor macro
    - ```#undef``` : undefine something 
    - ```#ifdef, #endif``` : return true if macro is defined, and what's in between will be executed
    - ```#ifndef```: return true if macro is not defined
    - ```#if ``` : test a compile time condition
    - ```#else```
    - ```#elif```
    - ```#endif```: end pre-processor conditional
    - E.g random example
        ```c
        #define A 10
        #ifdef A      //will return true, and the line below will be executed
        #include "lol.h"
        #endif
        #undef A      // remove definition of A
        #ifdef A      // What's next will not be executed
        #include "lol.h"
        #endif            
        ```        
    - E.g **include guard - Duplicate header inclusion, always include this!!**
        ```c
          //A.h
          #ifndef __A__
          #define  __A__
          ... //your headerfile
          #endif
          //B.h
          #ifndef __B__
          #define __B__
          #include "A.h"
          ...
          #endif
          // src.c
          #include "A.h"
          #include "B.h"  // preprocessing will expand this, and because of the include guards, no duplication
        ```
- Recursive Dependency
    - Compiler needs to know the size of a struct before compiling it. 
    - But now you have two structures dependent on each other 
    - Solution is "forward declaration": **tells the compiler that something will be defined in the future**
        ```c
        struct occ_t;     // This is forward declaration
        struct cmp{
              occ_t* occ; 
        };
        struct occ_t{
              cmp hee; 
        };
        ```
            
### Header files: 
- Header files are non-compilation units, do not compile header files!
- **Header files Contain anything that need to be exposed to source files. Each source file has a definition
of header. Also, it tells developers what is there, not how its done** :
    - structure
    - function declaration
    - Constants, Enumerations
    - Macros
    - Static inline functions
    
- header file works to solve: 
    - Define structure definitions before use
    - declare function prototype before use. 
    
- header files need to follow some rules: 
    - "Define-and-use" rule
        - When you define a structure that's dependent on another structure, you must define the other structure
        first. **This is because the compiler works from top to bottom**
    - "Declare-and-use" rule
        -  You must declare functions first, before using it! ("prototype" or "signature")
        -  Compiler doesn't need source files. 
    - **But a header file can only have one definition, (source file), otherwise.** This is why you need ***linking*** 
    to reuse source files.      
    
### Library
- A library is just **one compilation unit, with a bunch of object files**
- Two types of libraries: static and dynamic. 
    - static: lib<>.a
        - Create a static library: 
        ```shell script
        gcc -c src1.c -o src1.o
        gcc -c src2.c -o src2.o
        ar rs libsrc.a src1.o src2.o  #ar means "archive" You need to bundle the object files together
        #Linking 
        gcc -c application.c -o application.o
        gcc application.o -o output -L -lsrc  #1. This line is to link application.o to the library. 
        #-L means linking, and -l is short for "lib" or you can do /home/vm/...
        ```
    - dynamic: .so (shared object)
        ```shell script
        gcc -c -fPIC src1.c -o src1.o #PIC means Position-Independent-Code
        gcc -c -fPIC src2.c -o src2.o #PIC means Position-Independent-Code
        gcc src1.o src2.o -shared -o libsrc.so
        
        # Linking to Dynamic Library
        gcc -c application.c -o application.o
        sudo cp libsrc.so /usr/lib/
        sudo ldconfig
        gcc application.o -o out -ldll (linking)  # this doesn't have -L, 
      # because the dynamic lib is already in the shared location, so gcc will automatically search there.
        #you may also cp to /usr/local/lib
        ```
