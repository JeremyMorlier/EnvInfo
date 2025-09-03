import time
import os
import psutil
import random

def cpu_benchmark():
    """Measure CPU performance by calculating prime numbers."""
    start_time = time.time()
    primes = []
    for num in range(2, 10000):
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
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
    total_memory = psutil.virtual_memory().total / (1024 ** 3)  # in GB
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

    # Performance score (lower is better)
    performance_score = (cpu_time + memory_time + disk_time) / 3
    print(f"\nPerformance Score: {performance_score:.4f} seconds (lower is better)")

if __name__ == "__main__":
    main()
