cmake_minimum_required(VERSION 3.0.0)	#telling CMake
project(CALCULATOR VERSION 1.0.0)
add_subdirectory(my_lib)
add_executable(calculator 
main.cpp
)
target_link_libraries(calculator
	my_lib
)
