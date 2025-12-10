# Time Complexity Visualizer

A comprehensive tool for visualizing and analyzing the time complexity of different algorithms with both Python and Java implementations.

## 📋 Features

### Python Implementation (`Algorithm time complexiety visualizer.py`)
- **Performance Measurement**: Accurately measures algorithm execution time using `perf_counter()`
- **Multiple Trials**: Supports multiple trials per input size for reliable statistics
- **Beautiful Plots**: Enhanced matplotlib visualizations with customizable styling
- **Save Functionality**: Option to save plots as PNG files

### Algorithms Included

#### Search Algorithms
- **Linear Search** - O(n) complexity
- **Binary Search** - O(log n) complexity

#### Sorting Algorithms
- **Bubble Sort** - O(n²) complexity
- **Quick Sort** - O(n log n) average, O(n²) worst case
- **Merge Sort** - O(n log n) guaranteed

### Java Implementation (`AlgorithmVisualizer.java`)
- **Real-time Visualization**: Animated visualization of merge sort algorithm
- **Color-coded States**:
  - 🔵 Steel Blue: Default/unsorted elements
  - 🟠 Orange: Elements being compared
  - 🟢 Green: Sorted elements
- **Smooth Animation**: Configurable delay for visualization speed
- **GUI-based**: Swing-based user interface

## 🚀 Getting Started

### Prerequisites

#### Python
- Python 3.8+
- numpy
- matplotlib

#### Java
- JDK 8+

### Installation

#### Python Setup
```bash
# Clone the repository
git clone <repository-url>
cd TIme-Complexity-Visualizer-main

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
# Or manually:
pip install numpy matplotlib
```

#### Java Setup
```bash
# Navigate to the repository
cd TIme-Complexity-Visualizer-main

# Compile
javac AlgorithmVisualizer.java

# Run
java AlgorithmVisualizer
```

## 💻 Usage

### Python - Analyzing Time Complexity

```bash
python "Algorithm time complexiety visualizer.py"
```

This will:
1. Analyze Linear Search O(n)
2. Analyze Binary Search O(log n)
3. Analyze Bubble Sort O(n²)
4. Analyze Quick Sort O(n log n)
5. Analyze Merge Sort O(n log n)

Each analysis displays an interactive matplotlib plot showing how running time increases with input size.

#### Programmatic Usage

```python
from algorithm_time_complexity_visualizer import time_complexity_visualizer, quick_sort

# Analyze quick sort with custom parameters
time_complexity_visualizer(
    algorithm=quick_sort,
    n_min=100,
    n_max=5000,
    n_step=300,
    num_trials=3,
    save_plot=True
)
```

### Java - Visualizing Merge Sort

```bash
java AlgorithmVisualizer
```

This launches a GUI window showing:
- An animated merge sort visualization
- Real-time bar chart with color-coded elements
- Sorting progress and completion message

## 📊 Time Complexity Reference

| Algorithm | Best Case | Average Case | Worst Case | Space |
|-----------|-----------|--------------|-----------|-------|
| Linear Search | O(1) | O(n) | O(n) | O(1) |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) |
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |

## 📈 Example Output

When running the Python visualizer, you'll see plots like:

```
Time Complexity Analysis: linear_search
- Input sizes: 100, 400, 700, 1000, ..., 5000
- Shows how time increases linearly with input size
```

The Java visualizer displays an interactive window with animated bar sorting.

## 🔧 Customization

### Modify Algorithm Parameters

Edit the main execution section to customize analysis:

```python
# In "Algorithm time complexiety visualizer.py"
print("\n[1/5] Analyzing Linear Search - O(n)...")
time_complexity_visualizer(
    linear_search, 
    n_min=50,      # Start from 50 elements
    n_max=10000,   # Go up to 10,000 elements
    n_step=500,    # Step by 500 elements
    num_trials=5   # Run 5 trials for averaging
)
```

### Adjust Visualization Speed (Java)

In `AlgorithmVisualizer.java`:

```java
private static final int DELAY = 5;  // Reduce from 10 for faster animation
```

## 📚 How It Works

### Python Visualizer
1. Takes an algorithm and input size range
2. Measures execution time for each input size using high-precision timer
3. Plots the relationship between input size and execution time
4. Helps identify the actual time complexity pattern

### Java Visualizer
1. Creates a random array of integers
2. Visualizes merge sort algorithm step-by-step
3. Colors elements based on their sorting state
4. Updates display in real-time as sorting progresses

## 🎯 Learning Objectives

This project helps understand:
- ✅ How different algorithms scale with input size
- ✅ Practical differences between theoretical complexities
- ✅ Visual representation of sorting algorithms
- ✅ Performance measurement techniques
- ✅ GUI programming with Java Swing

## 📝 Notes

- **Python Timing**: Uses `time.perf_counter()` for accurate measurements
- **Java Visualization**: Runs sorting in a separate thread to prevent UI blocking
- **Input Validation**: Ensure positive integers for array sizes
- **Performance**: Larger input sizes for O(n²) algorithms may take considerable time

## 🤝 Contributing

Feel free to:
- Add more algorithms
- Improve visualizations
- Optimize performance measurements
- Add more sorting algorithms to the Java visualizer

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## 🐛 Troubleshooting

### Python Issues
- **Import Error**: Ensure numpy and matplotlib are installed
  ```bash
  pip install --upgrade numpy matplotlib
  ```
- **Plot not displaying**: Ensure display backend is available (works in Windows/Mac/Linux with GUI)

### Java Issues
- **Compilation Error**: Ensure JDK is installed correctly
  ```bash
  javac -version
  ```
- **Runtime Error**: The window might not appear if display server is unavailable

## 📞 Support

For issues or questions, please open an issue on the repository.

---

**Happy Learning! 🚀**
