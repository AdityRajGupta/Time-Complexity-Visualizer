# Usage Examples

## Python Visualizer

### Quick Demo - Linear Search Only
```python
from algorithm_time_complexity_visualizer import time_complexity_visualizer, linear_search

# Analyze linear search
time_complexity_visualizer(
    algorithm=linear_search,
    n_min=100,
    n_max=5000,
    n_step=300,
    num_trials=3,
    save_plot=False
)
```

### Analyze Multiple Algorithms
```python
from algorithm_time_complexity_visualizer import (
    time_complexity_visualizer,
    linear_search,
    bubble_sort,
    quick_sort,
    merge_sort,
    binary_search
)

# Compare different algorithms
algorithms = [
    (linear_search, 100, 5000, 300),
    (binary_search, 100, 100000, 10000),
    (bubble_sort, 10, 500, 50),
    (quick_sort, 100, 5000, 300),
    (merge_sort, 100, 5000, 300)
]

for algo, n_min, n_max, n_step in algorithms:
    print(f"\nAnalyzing {algo.__name__}...")
    time_complexity_visualizer(algo, n_min, n_max, n_step, num_trials=2)
```

### Save Plot to File
```python
from algorithm_time_complexity_visualizer import time_complexity_visualizer, quick_sort

# Save the plot
time_complexity_visualizer(
    quick_sort,
    n_min=100,
    n_max=5000,
    n_step=300,
    num_trials=3,
    save_plot=True  # This saves as 'quick_sort_complexity.png'
)
```

## Java Visualizer

### Run the Visualizer
```bash
javac AlgorithmVisualizer.java
java AlgorithmVisualizer
```

### Customize Array Size
Edit `AlgorithmVisualizer.java` and modify the main method:

```java
public static void main(String[] args) throws Exception {
    // Larger array for more impressive visualization
    int[] arr = new int[150];  // Instead of 20
    for (int i = 0; i < arr.length; i++) {
        arr[i] = (int) (Math.random() * 256);
    }
    // ... rest of code
}
```

### Adjust Animation Speed
In the class constants:

```java
private static final int DELAY = 5;  // Faster (was 10)
```

---

## Command Line Usage

### Option 1: Direct Execution
```bash
python "Algorithm time complexiety visualizer.py"
```

### Option 2: Quick Start Menu
```bash
python quickstart.py
```

### Option 3: Import as Module
```bash
python -c "from algorithm_time_complexity_visualizer import linear_search, time_complexity_visualizer; time_complexity_visualizer(linear_search, 100, 2000, 200)"
```

---

## Output Interpretation

### Linear Search Plot
- **Shape**: Linear (straight line)
- **Meaning**: Time increases proportionally with input size
- **Complexity**: O(n)

### Binary Search Plot
- **Shape**: Logarithmic (flat curve, slight increase)
- **Meaning**: Time increases very slowly with input size
- **Complexity**: O(log n)

### Bubble Sort Plot
- **Shape**: Quadratic (exponential curve)
- **Meaning**: Time increases significantly as input grows
- **Complexity**: O(n²)

### Quick Sort / Merge Sort Plot
- **Shape**: Linear-ish (slightly curved upward)
- **Meaning**: Efficient scaling with input size
- **Complexity**: O(n log n)

---

## Tips & Tricks

1. **Reduce Analysis Time**
   ```python
   # For quick testing, use smaller ranges
   time_complexity_visualizer(bubble_sort, 10, 200, 20)
   ```

2. **Multiple Runs for Consistency**
   ```python
   # Use more trials for noisy environments
   time_complexity_visualizer(algorithm, n_min, n_max, n_step, num_trials=5)
   ```

3. **Compare Two Algorithms**
   ```python
   import matplotlib.pyplot as plt
   
   sizes1, times1 = time_complexity_visualizer(quick_sort, 100, 5000, 300)
   sizes2, times2 = time_complexity_visualizer(bubble_sort, 10, 500, 50)
   
   plt.figure(figsize=(12, 6))
   plt.plot(sizes1, times1, 'o-', label='Quick Sort')
   plt.plot(sizes2, times2, 's-', label='Bubble Sort')
   plt.legend()
   plt.show()
   ```

4. **Export Results**
   ```python
   import json
   
   sizes, times = time_complexity_visualizer(linear_search, 100, 5000, 300)
   
   data = {
       'algorithm': 'linear_search',
       'input_sizes': sizes,
       'times': times
   }
   
   with open('results.json', 'w') as f:
       json.dump(data, f)
   ```

---

**For more information, see README_IMPROVED.md**
