## Memory
1. [Structure](https://www.tutorialspoint.com/cuda/cuda_memories.htm)
    <p align="center">
    <img src="https://www.tutorialspoint.com/cuda/images/device_code.jpg" height="height" width="width"/>
    <figcaption align="center">Memory Architecture with Low-capacity, High Bandwidth Memories</figcaption>
    </p>

    - This is for caching values without the slow DRAMs. 
    - Global Memory is slowest in the figure. All threads of any block may access it. 
    - Const memory is for storing read-only data (to host)
    - Shared memory can be accessed by threads on the same block, slower than register, faster than global memory

2. a group of threads is called a block, a group of blocks is a grid. A kernel is one grid
    - a block is run by one "Streaming Multiprocessor", which is shared by multiple CUDA blocks.
    <p align="center">
    <img src="https://developer-blogs.nvidia.com/wp-content/uploads/2020/06/kernel-execution-on-gpu-1.png" height="300" width="width"/>
    <figcaption align="center">Cuda Architecture</figcaption>
    </p>

    - max 1024 threads on a block, 65536 blocks max
    - To create the function  
        ```cpp
        ```

3. Memory limits
    - global memory (on Device DRAM, 2^31 bytes)
    - Constant memory (65536 bytes)

## Programming
[Some nice slides](http://users.umiacs.umd.edu/~ramani/cmsc828e_gpusci/lecture4.pdf)

1. You cannot print a device inside a ```__global__```function. 
    ```calling a __host__ function("std::vector<unsigned int, std::allocator<unsigned int> > ::data") from a __global__ function("histogram_gmem_atomics") is not allowed```
2. Basic compiling:   
  ```nvcc -o out hist.cu -ljpeg```

3. data types
    - ```float4``` is a struct with x, y, z, w,```make_float4(a,b,c,d)```
4. device quantifiers
    - ```host``` is CPU, host code can
        1. manage memory on both the device and the host
        2. launches kernels on the device.
    - Typical workflow:
        1. Declare and allocate memory host and device
        2. Initialize host data
        3. Transfer data from host to device
        4. launch kernel
        5. Transfer data from device back to host
    - function qualifier:
        1. ```__global__```: function called from host and executed on device
        2. ```__device__```: function called on device and executed on device
        3. ```__host__```: callable from host only. Ordinary C function, but can access device memory
        4. mix style  ```__host__```, ```__device__```, CPU, gpu code, reduce code-duplication
            ```cpp
            __device__ __host__ void init(int _w, int _h, int _subs) {}

            ```
5. [tutorial](https://zhuanlan.zhihu.com/p/34587739)
Nice to have a "grid-stride" loop. That is, increment by a 2d-grid size. This way, you can fully expand along the number of the grid size. 
    - Also, this can maximize memory coalescing (global memory is also allocated in a logical "grid" fashion, so if thread 0 executes 0, 1256, ... within a single warp, we can maximize the number of threads accessing the same shared memory block, which reduces number of memory loading). See [here](https://developer.nvidia.com/blog/cuda-pro-tip-write-flexible-kernels-grid-stride-loops/)

## CMake
  - For cuda, ```.cu``` file is required, so you have to build a static lib with that. (D)
    1. Because NVCC (the cuda compiler) can only recognize ```.cu``` files.
    2. Usually ppl put CUDA kernels into ```.cuh``` (D)

