cmake_minimum_required(VERSION 3.0.0)	#telling CMake
project(CALCULATOR VERSION 1.0.0)
add_library(math 
	addition_lol.cpp
	division.cpp)
add_library(print_result
	print_result.cpp
	)
add_executable(calculator 
main.cpp
)
target_link_libraries(calculator
math
print_result
)
