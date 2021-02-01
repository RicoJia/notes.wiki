## Basics
- Compiler: C++, you need to download IterativeMacros
- Motivation: 
	- You need to 1. compile each cpp files (functions will be placeholders for linking to solve). 2. Link them. They can take a lot of time.
	- Also, Modifications are made to some of these files and you might need to recompile them. 
	- Cmake is maintains a tree structure compilation order, and once you want to recompile, only the necessary ones will get recompiled. 
		- makefile is already doing that
	- Cmake vs Makefile: **C++ compilation is not the same across platforms, such as MS windows(VScode), Linux. CMake generates Make files cmake, across platforms**
- How it works
	- Read CMakeList.txt, and generate files in specified locations.
	- Root_dir has /build and CMakeList.txt	
		- cmake will generate files from the CMakeList Directory. 
	
## Operations
- Installation```cmake --version``` 
- Basic workflow
	```Cmake
	cd Build 
	Cmake ..	//This will generate CMakeCache.txt(subsequent build of the proj) and Makefile(for building the project) 
	make		//generate an executable in the build folder
	```	
	- If you change one source file, run make is enough
	- Else, of course you need to rerun cmake!

- In CMakeList.txt, commands are executed one by one. 
	```Cmake
	cmake_minimum_required(VERSION 3.0.0)	#telling CMake
	project(CALCULATOR VERSION 1.0.0)

	add_executable(calculator 
	main.cpp
	addition_lol.cpp
	division.cpp
	print_result.cpp
	) #sequence of the source files do not matter, so you don't have hierarchy here.
	```
	- Adding some hirarchy: 
		```Cmake
		add_library(math 
			addition_lol.cpp
			division.cpp)
		target_link_libraries(calculator
		math
		print_result
		)
		```
- target_dependencies
	- ```set_target_properties``` check how to build that. 
	- ```target_link_libraries(calculator PRIVATE math)``` 
		- PRIVATEhere prevents libs to be accessible to other libs. 
		- If A depends on B, B depends on C: 
			```Cmake
				target_link_libraries(B PUBLIC C)
				target_link_libraries(A PUBLIC B)
			```	
	- different targets should have different names. 

- add_executable
	- you can have more than 1 executables
	
## Errors
- Undefined reference: you cannot find the function definition. So you need other cpp files. 
