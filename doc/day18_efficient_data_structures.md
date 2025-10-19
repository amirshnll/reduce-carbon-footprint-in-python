# Day 18/30: Use Efficient Data Structures (set, dict, deque) Instead of Lists

Choosing the right data structure for your specific use case can significantly reduce your code's carbon footprint. Python provides specialized data structures like sets, dictionaries, and deques that are optimized for different operations and can be much more efficient than using lists for everything.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Using lists for operations they're not optimized for
from time import time

# Using a list as a queue (inefficient)
def process_queue_with_list():
    queue = []
    # Add items to the queue
    for i in range(100000):
        queue.append(i)
    
    # Process items from the front of the queue
    while queue:
        item = queue.pop(0)  # O(n) operation
        # Process item
        pass

start = time()
process_queue_with_list()
print(f"List as queue: {time() - start} seconds")
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Using specialized data structures
from collections import deque
from time import time

# Using a deque as a queue (efficient)
def process_queue_with_deque():
    queue = deque()
    # Add items to the queue
    for i in range(100000):
        queue.append(i)
    
    # Process items from the front of the queue
    while queue:
        item = queue.popleft()  # O(1) operation
        # Process item
        pass

start = time()
process_queue_with_deque()
print(f"Deque as queue: {time() - start} seconds")
```

## Key Points

- Lists have O(n) complexity for insertions/deletions at the beginning.
- Deques provide O(1) operations at both ends, making them ideal for queues.
- Sets provide O(1) lookups and are perfect for eliminating duplicates.
- Dictionaries offer O(1) key-value lookups and are great for mapping relationships.
- Using the right data structure can reduce CPU cycles and memory usage.

## How to Implement

1. Analyze your use case and identify the most common operations.
2. Choose the appropriate data structure based on these operations:
   - Use sets for unique collections with frequent membership testing.
   - Use dictionaries for key-value mappings.
   - Use deques for queues and stacks.
   - Use lists only when you need indexed access or simple sequences.
3. Convert existing code to use the more efficient data structure.
4. Test the modified code to ensure it produces the same results.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient (List as queue) | 0.7436 s ± 0.0175 s | 3.81 MB | 0.000000 kg CO₂ |
| Efficient (Deque as queue)  | 0.0302 s ± 0.0038 s | 3.83 MB | 0.000000 kg CO₂ |

## Benchmarking Methodology and Tools

To measure code performance and environmental impact, two main tools are utilized:

### CodeCarbon Package

CodeCarbon is a Python package designed to estimate the carbon footprint of computing. Here's how it works:

- Tracks CPU power consumption during code execution.
- Estimates CO₂ emissions based on geographical location and local power grid sources.
- Reports results in kilograms of CO₂.
- Provides options for saving results and generating analytical reports.
- Takes into account hardware specifications and usage patterns.

### Performance Benchmarking

The performance measurements are conducted using these key methods:

1. **Execution Time**: 
   - Uses `time.perf_counter()` for precise timing measurements.
   - Multiple test runs to calculate mean and standard deviation.
   - Results reported in seconds with statistical significance.
   - Eliminates system-level timing variations.

2. **Memory Usage**:
   - Employs the `tracemalloc` module for memory allocation tracking.
   - Measures peak memory usage during execution.
   - Reports results in megabytes.
   - Accounts for both heap and stack memory.

3. **Test Repetition**:
   - Each test typically runs 50 times.
   - Calculates mean and standard deviation for reliable results.
   - Eliminates random fluctuations and system noise.
   - Ensures statistical significance of results.

### Important Benchmarking Considerations

- Tests should be run under stable system conditions.
- Avoid running other resource-intensive applications during testing.
- System should be plugged into power to prevent power management interference.
- System temperature and environmental conditions can affect results.
- For fair comparison, different tests should be run consecutively under similar conditions.
- Results may vary based on hardware specifications and system load.
- Consider background processes and system services impact.

## Conclusion

By consciously selecting the most appropriate data structure for each task, you can write code that is not only faster and more memory-efficient but also consumes less energy. Replacing lists with sets, dictionaries, or deques where they are better suited reduces CPU cycles, shortens execution time, and ultimately lowers the carbon footprint of your applications. Adopt this practice early, measure the impact, and share the results with your team to foster a culture of sustainable coding.
