# My LeetGPU Solution

[LeetGPU](https://leetgpu.com/challenges)

## Getting Started with CUDA

This repo contains example CUDA code for vector addition, as well as a PyTorch solution.

### Prerequisites

- CUDA-capable GPU
- (Recommended) Linux | WSL Environment
- [NVIDIA CUDA Toolkit](https://developer.nvidia.com/cuda-downloads) installed
- CMake and a C++ compiler (for building CUDA code)
- Python 3 and [PyTorch](https://pytorch.org/) (for Python tests)

### Building and Running the CUDA Solution

1. **Navigate to the CUDA solution directory:**
   ```
   cd solution_cuda
   ```

2. **Compile the CUDA code:**
   ```
   nvcc -o vector_addition vector_addition.cu
   ```
   This generates the `vector_addition` executable.

3. **(Optional) If you have a test harness or would like to run, you can integrate with your input/output format or use it as a library.**

### Running the Python (PyTorch) Solution

1. **Navigate to the Python solution directory:**
   ```
   cd solution_python
   ```

2. **Install dependencies:**
   ```
   pip install torch
   ```

3. **Run the test:**
   ```
   python vector_addition.py
   ```

This will test the vector addition implementation using PyTorch on your GPU (if available).

### Additional Resources

- Watch [NVIDIA CUDA Beginner Tutorials](https://developer.nvidia.com/how-to-cuda-python)
- Refer to the [CUDA C++ Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/index.html)

