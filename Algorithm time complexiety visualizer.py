import time
import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, List, Tuple


def time_complexity_visualizer(
    algorithm: Callable,
    n_min: int,
    n_max: int,
    n_step: int,
    num_trials: int = 1,
    save_plot: bool = False,
) -> Tuple[List[int], List[float]]:
    """
    Measures and plots the running time of an algorithm for different input sizes.

    Args:
        algorithm: Function to analyze (takes n as parameter)
        n_min: Minimum input size
        n_max: Maximum input size
        n_step: Step size between measurements
        num_trials: Number of trials per input size (default: 1)
        save_plot: Whether to save the plot to file (default: False)

    Returns:
        Tuple of (input_sizes, average_times)
    """
    times = []
    input_sizes = list(range(n_min, n_max + n_step, n_step))

    for n in input_sizes:
        trial_times = []
        for _ in range(num_trials):
            start_time = time.perf_counter()
            algorithm(n)
            end_time = time.perf_counter()
            trial_times.append(end_time - start_time)
        
        avg_time = sum(trial_times) / len(trial_times)
        times.append(avg_time)

    # Create the plot
    plt.figure(figsize=(10, 6))
    plt.plot(input_sizes, times, 'o-', linewidth=2, markersize=8)
    plt.xlabel('Input Size (n)', fontsize=12)
    plt.ylabel('Running Time (seconds)', fontsize=12)
    plt.title(f'Time Complexity Analysis: {algorithm.__name__}', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    if save_plot:
        filename = f'{algorithm.__name__}_complexity.png'
        plt.savefig(filename, dpi=150)
        print(f"Plot saved to {filename}")

    plt.show()
    return input_sizes, times


# ==================== Algorithms ==================== #

def linear_search(n: int) -> int:
    """
    Linear Search - O(n) complexity.
    Simulates searching for the last element in an unsorted array.
    """
    arr = np.random.randint(0, 1000, n)
    target = arr[-1]
    for i in range(n):
        if arr[i] == target:
            return i
    return -1


def binary_search(n: int) -> int:
    """
    Binary Search - O(log n) complexity.
    Requires a sorted array.
    """
    arr = np.sort(np.random.randint(0, 1000, n))
    target = arr[n // 2]
    left, right = 0, n - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def bubble_sort(n: int) -> None:
    """
    Bubble Sort - O(n^2) complexity.
    Sorts array by repeatedly swapping adjacent elements.
    """
    arr = np.random.randint(0, 1000, n)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def quick_sort_helper(arr: np.ndarray, low: int, high: int) -> None:
    """Helper function for quicksort."""
    if low < high:
        pi = partition(arr, low, high)
        quick_sort_helper(arr, low, pi - 1)
        quick_sort_helper(arr, pi + 1, high)


def partition(arr: np.ndarray, low: int, high: int) -> int:
    """Partition helper for quicksort."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(n: int) -> None:
    """
    Quick Sort - O(n log n) average, O(n^2) worst case.
    Efficient divide-and-conquer sorting algorithm.
    """
    arr = np.random.randint(0, 1000, n)
    quick_sort_helper(arr, 0, n - 1)


def merge_sort_helper(arr: np.ndarray, left: int, right: int) -> None:
    """Helper function for merge sort."""
    if left < right:
        mid = (left + right) // 2
        merge_sort_helper(arr, left, mid)
        merge_sort_helper(arr, mid + 1, right)
        merge(arr, left, mid, right)


def merge(arr: np.ndarray, left: int, mid: int, right: int) -> None:
    """Merge helper for merge sort."""
    left_arr = arr[left:mid + 1].copy()
    right_arr = arr[mid + 1:right + 1].copy()
    
    i = j = 0
    k = left
    
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1


def merge_sort(n: int) -> None:
    """
    Merge Sort - O(n log n) complexity.
    Stable divide-and-conquer sorting algorithm.
    """
    arr = np.random.randint(0, 1000, n)
    merge_sort_helper(arr, 0, n - 1)


# ==================== Main Execution ==================== #

if __name__ == "__main__":
    print("=" * 60)
    print("TIME COMPLEXITY VISUALIZER")
    print("=" * 60)
    
    # Analyze Linear Search O(n)
    print("\n[1/5] Analyzing Linear Search - O(n)...")
    time_complexity_visualizer(linear_search, 100, 5000, 300, num_trials=3)
    
    # Analyze Binary Search O(log n)
    print("\n[2/5] Analyzing Binary Search - O(log n)...")
    time_complexity_visualizer(binary_search, 100, 100000, 10000, num_trials=3)
    
    # Analyze Bubble Sort O(n^2)
    print("\n[3/5] Analyzing Bubble Sort - O(n^2)...")
    time_complexity_visualizer(bubble_sort, 10, 500, 50, num_trials=2)
    
    # Analyze Quick Sort O(n log n)
    print("\n[4/5] Analyzing Quick Sort - O(n log n)...")
    time_complexity_visualizer(quick_sort, 100, 5000, 300, num_trials=3)
    
    # Analyze Merge Sort O(n log n)
    print("\n[5/5] Analyzing Merge Sort - O(n log n)...")
    time_complexity_visualizer(merge_sort, 100, 5000, 300, num_trials=3)
    
    print("\n" + "=" * 60)
    print("Analysis complete!")
    print("=" * 60)
