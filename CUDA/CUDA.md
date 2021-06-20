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
1. You cannot print a device inside a __global__function. 
    ```calling a __host__ function("std::vector<unsigned int, std::allocator<unsigned int> > ::data") from a __global__ function("histogram_gmem_atomics") is not allowed```
2. Basic compiling:   
  ```nvcc -o out hist.cu -ljpeg```

3. CMake
  - For cuda, ```.cu``` file is required, so you have to build a static lib with that. (D)
    1. Because NVCC (the cuda compiler) can only recognize ```.cu``` files.
    2. Usually ppl put CUDA kernels into ```.cuh``` (D)

