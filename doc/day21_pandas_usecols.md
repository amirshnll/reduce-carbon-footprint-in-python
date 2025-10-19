# Day 21/30: Use pandas.read_csv(usecols=...) to Load Only Needed Columns

When working with large CSV files, loading only the columns you need can significantly reduce memory usage and processing time. Using the `usecols` parameter in pandas' `read_csv()` function can help decrease your code's carbon footprint by minimizing unnecessary data loading.

## Inefficient Approach (Higher Carbon Footprint)

```python
# Loading all columns when only a few are needed
import pandas as pd

# Load the entire dataset
def analyze_sales_data(file_path):
    # Load all columns from a large CSV file
    df = pd.read_csv(file_path)
    
    # But only use a few columns for analysis
    result = df[['date', 'product', 'sales']].groupby(['date', 'product']).sum()
    return result

# Example usage with a large CSV file
sales_analysis = analyze_sales_data('large_sales_data.csv')
```

## Efficient Approach (Lower Carbon Footprint)

```python
# Loading only the needed columns
import pandas as pd

# Load only necessary columns
def analyze_sales_data_efficient(file_path):
    # Specify only the columns we need
    df = pd.read_csv(file_path, usecols=['date', 'product', 'sales'])
    
    # Perform the same analysis
    result = df.groupby(['date', 'product']).sum()
    return result

# Example usage with a large CSV file
sales_analysis = analyze_sales_data_efficient('large_sales_data.csv')
```

## Key Points

- Loading unnecessary columns wastes memory and processing power.
- The `usecols` parameter allows selective loading of only needed columns.
- Reduced memory usage leads to fewer disk operations and less CPU/RAM activity.
- Particularly impactful for wide datasets with many columns.
- Can dramatically speed up data loading and processing.

## How to Implement

1. Identify which columns are actually needed for your analysis.
2. Use the `usecols` parameter in `pd.read_csv()` to specify only those columns.
3. Pass column names as a list: `usecols=['col1', 'col2', 'col3']`.
4. Alternatively, use column indices: `usecols=[0, 1, 5]`.
5. For more complex selection, use a callable function: `usecols=lambda col: col.startswith('sales_')`.

## Performance Comparison
All benchmarks were captured on an Apple M2 Pro 16-inch (2023) with 16 GB RAM running macOS 15.6.1 while the laptop was plugged into power. Each measurement represents the mean of 50 runs.

| Approach | Execution Time | Peak Memory Usage | Estimated Emissions |
|----------|---------------|-------------------|---------------------|
| Inefficient Approach | 0.0050 s ± 0.0026 s | 0.56 MB | 0.000000 kg CO₂ |
| Efficient Approach   | 0.0030 s ± 0.0013 s | 0.42 MB | 0.000000 kg CO₂ |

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

Using the `usecols` parameter in pandas' `read_csv()` function is a simple yet effective way to reduce your code's carbon footprint when working with large CSV files. By loading only the data you need, you minimize memory usage, disk I/O, and CPU activity, which directly translates to energy savings. This approach is particularly beneficial for data science workflows that process large datasets regularly.