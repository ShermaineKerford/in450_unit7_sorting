"""
IN450 - Sorting Algorithm Analysis & Optimization

Baseline algorithm: Bubble Sort
Optimization attempts:
  1) Early exit if no swaps
  2) Reduce inner loop range each pass (because end becomes sorted)

Alternative algorithm for comparison:
  Python built-in sorted() which uses Timsort
  Source: https://docs.python.org/3/howto/sorting.html
"""

import random
import time
import copy


# -----------------------------
# 1) Sorting Algorithms
# -----------------------------

def bubble_sort_basic(arr):
    """Baseline bubble sort (very slow for large data)."""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def bubble_sort_optimized(arr):
    """
    Optimized bubble sort:
      - Early exit if no swaps happen in a pass
      - Shrink inner loop each pass because the end portion is already sorted
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        # last i elements are already sorted
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def timsort_builtin(arr):
    """Alternative algorithm using Python’s built-in sort (Timsort)."""
    return sorted(arr)


# -----------------------------
# 2) Timing Helper
# -----------------------------

def time_algorithm(algorithm_func, dataset):
    """
    Times an algorithm using perf_counter for accuracy.
    Uses a DEEP COPY so each algorithm sorts the same starting data.
    """
    data_copy = copy.deepcopy(dataset)

    start = time.perf_counter()
    result = algorithm_func(data_copy)
    end = time.perf_counter()

    elapsed = end - start

    # Simple correctness check: confirm result is sorted
    if result != sorted(dataset):
        raise ValueError(f"ERROR: {algorithm_func.__name__} did not sort correctly!")

    return elapsed


# -----------------------------
# 3) Create Datasets
# -----------------------------

def create_datasets():
    """
    Create three datasets: small, medium, large.
    Adjust sizes if bubble sort takes too long on your machine.
    """
    random.seed(42)  # keeps results consistent between runs

    small = [random.randint(1, 1000) for _ in range(10)]

    # Bubble sort can be VERY slow at large sizes.
    # Start safe and adjust if needed.
    medium = [random.randint(1, 100000) for _ in range(1000)]
    large = [random.randint(1, 1000000) for _ in range(5000)]

    return small, medium, large


# -----------------------------
# 4) Run Experiment
# -----------------------------

def run_experiment():
    small, medium, large = create_datasets()

    algorithms = [
        ("Bubble Sort (Basic)", bubble_sort_basic),
        ("Bubble Sort (Optimized)", bubble_sort_optimized),
        ("Built-in sorted() (Timsort)", timsort_builtin)
    ]

    datasets = [
        ("Small (10 items)", small),
        ("Medium (1,000 items)", medium),
        ("Large (5,000 items)", large)
    ]

    results = []

    print("\n" + "=" * 70)
    print("SORTING ALGORITHM ANALYSIS RESULTS")
    print("=" * 70)

    for dname, data in datasets:
        print(f"\nDataset: {dname}")
        print("-" * 70)

        for aname, afunc in algorithms:
            elapsed = time_algorithm(afunc, data)
            results.append((dname, aname, elapsed))
            print(f"{aname:30s}  Time: {elapsed:.6f} seconds")

    print("\n" + "=" * 70)
    print("DONE")
    print("=" * 70)

    return results


if __name__ == "__main__":
    run_experiment()
