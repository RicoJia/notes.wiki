## Basics
- Compiler: C++, you need to download IterativeMacros
  - ```g++ -std=c++14 -pthread A.cpp -o a.out```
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
	
- wget boost; mske a build; boost header files.. ; crow
	how to build a library:
		- wget to download the tar.gz
		- directory structure: 
		```
		third_party/boost -> include/name (all headers)
						  -> lib (all libyaml.a)
		```
- Commands, function, macro names,are case insensitive. **variable names are case sensitive!!**
	
## Examples
- Installation```cmake --version``` 
0. Basic workflow
	```Cmake
	cd Build 
	Cmake ..	//This will generate CMakeCache.txt(subsequent build of the proj) and Makefile(for building the project) 
	make		//generate an executable in the build folder, USING GNU make. If you use another build system such as Ninja, do ninja
	```	
	- If you change one source file, run make is enough
	- Else, of course you need to rerun cmake!
1.  Example with included files 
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
		add_library(math	#assume the headers and src files are in the same folder. 
			addition_lol.cpp
			division.cpp)
		target_link_libraries(calculator
		math
		print_result
		)
		```
2. Example with an library (main.cpp **does not specify the lib name yet!**)
	- root_dir CMakelist.txt
		```Cmake
		cmake_minimum_required(VERSION 3.0.0)	#telling CMake
		project(CALCULATOR VERSION 1.0.0)
		add_subdirectory(my_lib)
		add_executable(calculator 
		main.cpp
		)
		target_link_libraries(calculator
			my_lib
		)
		```
	- in my_lib
		```Cmake
		add_library(my_lib
			er	c/addition_lol.cpp
			src/division.cpp
			src/print_result.cpp
			)
		target_include_directories(
			my_lib PUBLIC include
			)
		```
3. Example with relative lib: from the above, make such modifications: 
	- my_lib Directory strucuture: ```my_lib_dir/include/my_lib```, so src file will use my_lib/...
	- in **both lib and main.cpp, use relative path: my_lib/addition.h**

## Commands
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

- add_dependencies(webserver_helloworld util)	
	- THIS IS GOLDEN, cmake enforces libutil.a to be built in the corresponding $CMAKE_BINARY_DIR. If you have one thread, I guess it's fine, but if you have multiple threads, this saves lives. 
	- can be used to make sure only one lib is built. 

- add_executable
- you can have more than 1 executables
- add_subdirectory(RELATIVE_PATH)
- ```build``` sometimes has ```debug``` and ```release```
- Build a lib if you want to share with others
- In a lib, ```include```, and ```source``` 
- if your library is organized in multiple libs, this command tells cmake to find other CMakelist.txt in those paths
- Make a lib 
```Cmake
add_library(NAME src)
	target_include_directories(name PUBLIC include)	
	```
	- target_include_directories(name PUBLIC include)	
		- #this automatically sets INTERFACE_INCLUDE_DIRECTORIES propertY of the lib, so in main.cpp doesn't need to worry about the path.  
		- Similar commands to ```target_include_directories```, ```target ...``` require TARGET_NAME scope(PUBLIC,...) INCLUDE
		- ```include_directories``` doesn't limit the scope of the include directory to the target
		- PRIVATE, PUBLIC, INTERFACE will propagate the dependencies. 
			- two things to care about: lib's public API or its own implementation
			- Private: when A links B as private = A uses B in its own implementation only. 
			- Interface: A links B as interface = A uses B only for its public API, not for implementation (hpp counts?)
				- interface library? for header only: A .hpp code is ok - just make sure it gets included in discovery_server build.
, so crow can be included in the build directly no need to make it a static library - this will also solve issue 1. Above. You just link the boost libraries that you need. 

			- Public: combo of both.  
				- Caveat: 
					- **static libs do not carry info about its dependencies. Say A links B as private, A is built as a static lib, and C links A, then C needs B added to the linker command.** 		
						- solution: 
					 ```cmake
					 # in the lib side: 
						INCLUDE_DIRECTORIES("${BOOST_DIR}/include")
						LINK_DIRECTORIES("${BOOST_DIR}/lib")	#if you have lib.a ...
						... All the libs util depend on!		
						#if you have other unbuilt lib targets, you can do add_library as well, 						
						
					# in the application side: 
						INCLUDE_DIRECTORIES("${BOOST_DIR}/include")
						LINK_DIRECTORIES("${BOOST_DIR}/lib")
						add_executable(webserver_helloworld webserver_helloworld.cpp)
						add_dependencies(webserver_helloworld util)	#THIS IS GOLDEN, cmake enforces libutil.a to be built in the corresponding $CMAKE_BINARY_DIR. If you have one thread, I guess it's fine, but if you have multiple threads, this saves lives. 
						target_link_libraries(webserver_helloworld "${UTIL_LIB}" "${CMAKE_THREAD_LIBS_INIT}")	#This just links the library, doesn't enforce the the lib to be built successfully before we link
						```


## Strings and Texts, Variables
- Do not use the script mode (-p empty). It doesn't allow **cmake commands**
	```Cmake
		message("${VAR}") does not remove ; in ${VAR}, if VAR is a list 
		message(${VAR}) does remove ; and white spaces
	```
- A list is a ; separated string
- Variables	- all variables are of string type. You can dereference by ${VAR}
	```Cmake
		set (Name Bob Smith)	# This actually set Name to a list of strings: Bob; Smith. 
		set (Name Bob; Smith)	# Equivalent to the above
		set (Name "Bob Smith")	# this gives you a single string as output
	```
	- Dereferencing a variable
		```Cmake
			set(VAR OFF)
			set(VAR2 VAR)	
			VAR2	#this prints var
			${VAR2}	#This prints off, because ${} is Dereferencing
		```
	- String processing: 
		```set(VAR 1 2 3 4 ...)``` you can use 1-N or -1...-N (right Ato left) positions for parsing the string. 
		- Example 
			```Cmake
				set(VAR a b c;d "e;f" 2.7 "Hello there")
				list(APPEND VAR 1.6 XX)	#will add 1.6;XX to the list
				list(REMOVE_AT VAR 2 -3)	#will remove c, 
				list(REMOVE_ITEM VAR a 2.7)	#what is REMOVE_ITEM? removes a and 2.7 from the list!
				list(INSERT_ITEM 2 XX 2.7) #insert after position 2. 
				list (REVERSE_VAR)
				list(REMOVE_DUPLICATES VAR)
				list(SORT VAR)	
			```
			- every string is an item in the list, except the "Hello there" is a whole item. 
			- 2.7 is a separate item. 	
		- Other utils
			```Cmake
				list(LENGTH VAR len_var)	#len_var = the number of items in the list
				list(GET VAR 2 5 7 sublist)
				list(SUB_LIST 2 3 sublist2)	#start at position2, length is 3. 
				list(JOIN VAR ++ str_var)	#str_var = a++b++c++d...
			```
	- cache variables
		- you can store some variables in ```CMakeCache.txt```
		- Use cache variable as kind of a "default value", there are 500+ cache variables!!
			- CMake will first find the locally defined variable, then the global scoped variables. 
			- **cache variables are global**
		- Inside, there are variables set by the env, also variables set by ourselves
		- Set and use a cache variable
			```Cmake
				set(A "123" CACHED STRING "This is a comment")  
				message(CACHED ${A})	
				message(${A})	# will return 123
				set(A "000")	
				message(${a})	#will return 000 as local variables will be taken first. 
			```
		- modify a cache variable: **you may use this when first installing something**
			```Cmake
				set(A "123" CACHED STRING "COMMENTS")	#this will be run only during the first time cmake is run. Afterwards, the CMakeCache.txt has been created, so no set commands can change the cache variable
				set(A "lol" CACHED STRING "COMMENTS")	#This is not gonna change anything. 
				set(A "lol" CACHED STRING "COMMENTS" FORCE)	# This will change the cache variable (in CMakeCache), but this is not recommended,because the user may not be aware of it. when using -D
			```
			- or use -D (the recommended way)
				```Cmake
					cmake -Dname=hcharile ..
				```
		- Common cache variables
			 ```Cmake
				CMAKE_VERSION
				CMAKE_MAJOR_VERSION	#3
				CMAKE_MINOR_VERSION	#0
				CMAKE_PATCH_VERSION #2

				CMAKE_PROJECT_NAME	#Name of the top level project 
				PROJECT_NAME	#name of the current level project (like a lib name)

				CMAKE_GENERATOR	#GNU Make, Ninja, etc. you can also use cmake -G... to do the same thing. 

				CMAKE_CURRENT_SOURCE_DIR #the directory of the CMakeList.txt 
				CMAKE_INSTALL_PREFIX	#/usr/local

				PROJECT_SOURCE_DIR

				CMAKE_SOURCE_DIR 
			 ```
	- Environment variable 
		- also has global scopes, but not stored in cache files
		- Use
			```Cmake
				set (ENV var value)
				$ENV{var}
			```
- Crazy stuff:
	``````
## Conditionals
- Basic Examples
	```Cmake
		if(<condition>)
			<Commands>
		elseif()
		Else
		endif()
	```
	- keywords for TRUE: ON, YES, TRUE, Y, a non-zero number
	- keywords for FALSE: OFF, NO, FALSE, N, 0, **IGNORE, NOTFOUND, "", string ending with NOT-FOUND**
	- Everything else will be treated as a variable, and its value will be evalutated . 
- Tests
	- Unary tests is to see if something exists
		```Cmake
			if (COMMAND target_link_libraries)	#evaluates true if the given command is found
			if (DEFINED VAR)	# evaluates true if VAR has been DEFINED
			if (EXISTS FILE_PATH)#if file exists
		```
	- Binary Tests	
		```Cmake
			if (Name1 STRLESS Name2)	
				STRGREATER
				STREQUAL		#chars are compared one by one based on ASCII. 
		```
	- Boolean: NOT, OR, AND
## loops
- while loop 
	```Cmake
		while(NOT VAR STREQUAL "aaaaa")
			set(VAR ${VAR}a)
		endwhile()
	```
- For-each loop 
	-	Vanila
		```Cmake
			foreach(Name Alice Bob Chi)
				...
			endforeach()
		```
	- in list
		```Cmake
			for_each(x IN LISTS list1 list2 list3)
			endforeach()
		```
	- range: 
		```Cmake
			foreach(x RANGE 10)	#from 0-10, all inclusive 
			foreach(x RANGE 10 20)	#from 10-20, all inclusive
			foreach(x RANGE 10 20 3)	# step size 3. 
		```
		- **start and stop are all inclusive!!** 

## Functions 
- Basic Use 
	```Cmake
		function(print_detail var)
			message("My name is ${var}")
		endfunction()
		print_detail(Ruotong)
	```
- Tricky: **You might need to do ${${}} for vars**
	```CMake
		fucntion(print_detail var)
			message(My name is ${var*})
		endfunction()
		set (name "Ruotong")
		print_detail(${name})
	```
- function scopes
	- In Cmake, **ALL variables outside of the function will be made a local copy inside a function. Then, the function will operate on the local copy**
	- Cmake functions cannot return values. work around is changing parent scope var using ```PARENT_SCOPE```
	- E.g, 
		```CMake
			set (Name Charlie)
			function (print_detail)
				message(${Name})	#prints Charlie, because a local copy of the variable is created
				set(Name Bob PARENT_SCOPE)	#will set parent scope
			endfunction()
		```
	- ```add_subdirectory(dir_1 dir_2)``` actually creates a separate function scope
		```Cmake
			#CMakeList_Parent.txt
			set (Name Charlie)
			add_subdirectory(child_dir)
			
			# CMakeList_child.txt
			message(${Name})	#prints Charlie, treat this as a function scope
		```
- What if there are more than 1 function gets defined? 
	```Cmake
		fuction(print_detail var) ...	#1
		fuction(print_detail var) ...	#2
		fuction(print_detail var) ...	#3

		print_detail(name)	#3 gets called
		_print_detail(name)	#2 gets called
		__print_detail(name)	#Error, you can only print the last 2 definitions of a function.
	```
- Optional Arguments: Cmake actually has special variables for storing info about args. 
Also, **you can supply more than args required!**
	```Cmake
		function(print_result name)	
			message(${ARGV0})	# print Bob
			message(${ARGV1})	#print Alice
			message(${ARGV2})	#prints nothing, since we only have 2 args here

			message(${ARGC})	#C is for count, so 2
			message(${ARGV})	#V is verbose, prints all args
			message(${ARGN})	#N is optional, so Alice. 
		endfunction()
		print_result(Bob Alice)
	```
- Macros
	- Similar to functions, but 1. does string replacement 2.**do not create a child scope, everything in parent scope**
		```Cmake
			macro (print_detail name)
				message(${name})	#Bob
				set name="Charlie"	# Creating a new parent scope var
				message(${name})	#Charlie is printed, since ${name} was copied and pasted as text-replacement. Parent Scope name has been changed. 
			endmacro()
			print_detail(Bob)
		```
## Modules
- Basics
	- a module can be seen as a part of a CMakeList.txt, that can be reused. 
	- a module has .cmake. CMakeList.txt is a "List File"
	- Use a system module: in default location ```/usr/local/share/..?```
		```Cmake
			include(some_module)
			some_module(VAR)
		```
	  - Make our own module
		- File structure: 
			```
				module
					- CMakeList.txt
					- my_module.Cmake
					- build
			```
		- CMakeList.txt
			```Cmake
				cmake_minimum_required(3.0.2)
				project(my_calc)
				list(APPEND CMAKE_MODULE_PATH <path to module dir>)	#MUST specify path
				include(my_module)
			```
		- my_module.Cmake, **Does not create another function scope!**
			```
				message("Hola")		# this module is just another part of CMakelist.txt
			```

## Using a package
	- Download, Compile, Install (install is in usr
		- install is to copy items to the default location /usr/local/include/<package>(h) and /usr/local/lib/<package> (src), so other ppl can find it. 
		- verify by ```message(${CMAKE_INSTALL_PREFIX})```, you will see /usr/local
		- Two options
			``` CMake
			#using the files option, to copy the my_math_addition file to the destination
			install(FILES ${CMAKE_CURRENT_SOURCE_DIR}/include/my_math addition.h DESTINATION ${CMAKE_INSTALL_PREFIX}/include/my_math)```
#or
			# Or assume you have my_math built, as a target using add_library 
			install(TARGETS my_math DESTINATION ${CMAKE_INSTALL_PREFIX}/lib/my_math)		
		- Install It
			```shell_script
			cmake ..
			make		# if you already have Makefile from previous builds, cmake.. can be omitted
			sudo make install	# this will put the files to the path
			```
	- make install for makefile in a differnt directory ```make -C DIRECTORY install```

	- Install a package that could be included by other packages
			```Cmake
			install(TARGETS my_math EXPORT my_export DESTINATION ${CMAKE_INSTALL_PREFIX}/lib/my_math)		#create my_export-config.cmake files

			install(EXPORT my_export FILE my_math-config.cmake DESTINATION ${CMAKE_INSTALL_PREFIX}/lib/my_math)	# put my_export-config.cmake in the designated path. The FILE option renames my_export-config.cmake

			target_include_directories(my_math PUBLIC 
				$<INSTALL_INTERFACE:include>
				$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
				)

			#Set Generator Expressions to change ```INTERFACE_INCLUDE_DIRECTORIES``` otherwise, when we do ```target_include_directories(my_math PUBLIC include)```, this property will be ```/home/.../ the whole path``` . So you replace it with

			```
 
		- Find_Package
			```Cmake
			find_package(ABC)	#find ABC-config.cmake in /usr/local/lib/ABC (1 of many), also, ABC_FOUND is set here!
			if (ABC_FOUND)
				#do stuff
			else()
				message(FATAL_ERROR "my math not found")
			endif()
			```
			- Find_Package also has a module mode, (we've been using the config mode so far, so module mode will try to find in **CMAKE_MODULE_DIR**i for Findmy_math.cmake, a cache variable. )

## Linking to External Libs
- Basics
	- find_package has 2 modes
		- ```find_package(ABC CONFIG)``` is the config mode, which searches for ```ABC-config.cmake```, This is kept in ```/usr/local```
		- ```find_package(ABC MODULE)``` , which searches for ```FindABC.cmake```, this is kept in your own project
	- If a package is not built by cmake, it still might have Find* or *config.cmake files. 
		- or if it uses a software called ```pkg-config```, then we might be able to use the pkg. 
	- Building 
		- build_essentials include gcc and g++
		- When you build, you might see "fail to build something", those are optional. 
		- ```make -j7``` means run make on 7 threads, but this might fail sometimes. 
		- General workflow 
			```shell_script
			#download dependencies, 
			#download src from git
			mkdir build 
			cd build
			cmake ..
			make 
			sudo make install
			```
		- If you can't find ```.h file```, try to download -dev or -devel package 
- Use an external lib
	- always in config mode
	```Cmake
		Find_Package (OpenCV REQUIRED)	#1. becareful with cases, since cmake will search for OpenCVConfig.cmake; 
		# REQUIRED will make CMake throw an error if not found, else it's treated as an optional package.
		
		# there are no .so or .a files explicitly
		#so you need to find them using these paths by convetion:
		#libraries: XYZ_LIBRARIES / XYZ_LIBS
		#inlude Dir: XYZ_INCLUDES / XYZ_INCLUDE_DIR
		#find /usr -name *opencv*cmake
		add_executable(DisplayImage main.cpp)
		target_include_directories(DisplayImage PRIVATE ${OpenCV_INCLUDE_DIRS})	#from OpenCVConfig.cmake 
		target_link_libraries(DisplayImage PRIVATE ${OpenCV_LIBS})
	```

## Misc 
- Execute a bash Commands
	- ```execute_process(COMMAND "echo "holi"")```
- Commenting in Cmake
	```Cmake
		#Comments
		#[[		
			MULTILINE COMMENTS
		#]]

		#uncommenting 
		##[[

		##]]

		# nested COMMENTS
		#[==[ This is comment line 1
			comment 1
				#[=[
				comment 2
				#]=]
		#]==]
	```
- Use Cmake cache variable in cpp: 
	```cmake 
		add_definitions(-Dsomevariablename="${CMAKE_SOURCE_DIR}")
	```
	```cpp
		std::cout<<some_var; 
	```
- run cmake in script mode, -p, in bash
	```bash
		#step 1: use which Cmake to get the cmake path. say /usr/bin/cmake
		#step2: chmod +x CMakeList.txt
		#in bash file
		./CMakeList.txt 

		#or 
		cmake -P CmakeLists.txt
	```
- Debug and Release mode
	- If you don't have any external Libraries as dependencies
		```Cmake
			cmake -DCMAKE_BUILD_TYPE=Debug
			cmake -DCMAKE_BUILD_TYPE=RELEASE
		```
		There will be two dirs: release and build
		- release is faster, that's because CMake will flip the compiler flags accordingly.
	- Use an external Lib in Debug, Release
		```Cmake
			#step 1: download the lib binaries into two folders: /somepath/debug/libXX.so and /somepath/release/libXX.So
			#step 2: in you CMakeLists.txt
			target_link_libraries(my_app
				debug /somepath/debug/libXX.so 
				release /somepath/release/libXX.So
			)
			#step3 : run cmake -DCMAKE_BUILD_TYPE=debug or release, then the right lib will be linked. Note that you have to supply -DCMAKE_BUILD_TYPE, otherwise there will be errors. 
		 ```

## Errors
- Undefined reference: you cannot find the function definition. So you need other cpp files. 
- Your Library file cannot file header file: change ```target_link_libraries``` property to public or something. This can happen in make.  
