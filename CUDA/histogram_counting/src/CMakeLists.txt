cmake_minimum_required(VERSION 3.0.2)
project(hello_world_lib)
enable_language(CUDA)
set(PACKAGE_VERSION 1.0)

find_package(CUDA)

if (CUDA_FOUND)
    message("CUDA found, using device squaring!")
else()
    message("CUDA not found, doing something alternatively")
endif()

set(CUDA_NVCC_FLAGS ${CUDA_NVCC_FLAGS} -gencode arch=compute_52,code=compute_52 -gencode arch=compute_62,code=compute_62)

set(CMAKE_CXX_FLAG "-g -Wall -std=c++11")

cuda_add_library(hello_world_lib hello_world.cu)
target_link_libraries(hello_world_lib pthread)
target_compile_options(hello_world_lib PUBLIC -fPIC -std=c++11)
set_target_properties(hello_world_lib
                       PROPERTIES CUDA_SEPARABLE_COMPILATION ON)

add_executable(hello_world hello_world.cpp)
target_link_libraries(hello_world hello_world_lib)
