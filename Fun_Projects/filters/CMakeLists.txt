cmake_minimum_required(VERSION 3.21.0)	#telling CMake
project(filters VERSION 1.0.0)

add_library(filters STATIC particle_filter.cpp)
target_include_directories(include/)
