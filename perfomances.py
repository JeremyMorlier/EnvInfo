import time
import os
import psutil
import random
import numpy as np


def cpu_benchmark():
    """Measure CPU performance with matrix multiplication."""
    # Create two large random matrices
    size = 1000
    A = np.random.rand(size, size)
    B = np.random.rand(size, size)

    # Time the matrix multiplication
    start_time = time.time()
    C = np.matmul(A, B)
    end_time = time.time()

    return end_time - start_time


def memory_benchmark():
    """Measure memory performance by creating and accessing a large list."""
    start_time = time.time()
    data = [random.random() for _ in range(10**6)]
    sum(data)
    end_time = time.time()
    return end_time - start_time


def disk_benchmark():
    """Measure disk I/O performance by writing and reading a file."""
    filename = "benchmark_temp.txt"
    data = "".join([str(random.random()) for _ in range(10**5)])

    # Write
    start_time = time.time()
    with open(filename, "w") as f:
        f.write(data)
    write_time = time.time() - start_time

    # Read
    start_time = time.time()
    with open(filename, "r") as f:
        content = f.read()
    read_time = time.time() - start_time

    # Cleanup
    os.remove(filename)

    return write_time + read_time


def get_system_info():
    """Get basic system information."""
    cpu_count = psutil.cpu_count(logical=True)
    total_memory = psutil.virtual_memory().total / (1024**3)  # in GB
    return cpu_count, total_memory


def main():
    print("Running benchmarks...\n")

    # System info
    cpu_count, total_memory = get_system_info()
    print(f"System Info: {cpu_count} CPU cores, {total_memory:.2f} GB RAM")

    # Benchmarks
    cpu_time = cpu_benchmark()
    memory_time = memory_benchmark()
    disk_time = disk_benchmark()

    # Results
    print("\nBenchmark Results:")
    print(f"CPU Time: {cpu_time:.4f} seconds")
    print(f"Memory Time: {memory_time:.4f} seconds")
    print(f"Disk I/O Time: {disk_time:.4f} seconds")


if __name__ == "__main__":
    main()
