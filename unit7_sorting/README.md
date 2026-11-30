# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.


## Implementation Summary

For this assignment, I implemented Bubble Sort and Merge Sort in Python using basketball player scores as a real-world sorting example. Both algorithms sorted the scores in ascending order without modifying the original datasets.

### Bubble Sort

Bubble Sort repeatedly compared adjacent values and swapped them when they were out of order. I also implemented an early termination condition that stopped the algorithm when no swaps occurred during a complete pass.

### Merge Sort

Merge Sort used a recursive divide-and-conquer approach. The algorithm divided the original list into smaller halves, recursively sorted each half, and merged the sorted halves together.

## Dataset Testing

I tested both sorting algorithms using two different datasets.

### Dataset #1

- Original list: `[25, 18, 32, 12, 21, 40, 15]`
- Bubble Sort: `[12, 15, 18, 21, 25, 32, 40]`
- Merge Sort: `[12, 15, 18, 21, 25, 32, 40]`

### Dataset #2

- Original list: `[28, 14, 35, 22, 14, 30, 8, 35]`
- Bubble Sort: `[8, 14, 14, 22, 28, 30, 35, 35]`
- Merge Sort: `[8, 14, 14, 22, 28, 30, 35, 35]`

Both algorithms successfully produced identical sorted results for each dataset.

## Edge Case Testing

I tested five different edge cases to verify that both algorithms handled different input conditions correctly.

- **Empty list:** Both algorithms returned an empty list without producing errors.
- **Already sorted list:** Both algorithms maintained the existing order. Bubble Sort terminated early because no swaps were needed.
- **Reverse sorted list:** Both algorithms successfully rearranged the values in ascending order.
- **Duplicate values:** Both algorithms sorted the values while retaining all duplicate elements.
- **Single element list:** Both algorithms returned the original value without requiring comparisons or swaps.

## Performance Analysis

I generated a dataset containing 5,000 random basketball scores and used Python's `time.perf_counter()` function to measure the execution time of each sorting algorithm. I also used a random seed to ensure that the dataset could be reproduced across multiple program executions.

### Execution Times

| Algorithm | Dataset Size | Execution Time |
|-----------|--------------|----------------|
| Bubble Sort | 5,000 | 1.79172404 seconds |
| Merge Sort | 5,000 | 0.01493674 seconds |

Merge Sort performed approximately 120 times faster than Bubble Sort during this test. This demonstrated the efficiency difference between Bubble Sort's average time complexity of O(n²) and Merge Sort's time complexity of O(n log n).

### Time Complexity Comparison

| Algorithm | Best Case | Average Case | Worst Case |
|-----------|-----------|--------------|------------|
| Bubble Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |

Although Bubble Sort used a simpler approach, Merge Sort was more efficient when processing larger datasets. Merge Sort required additional memory to divide and merge lists, which demonstrated a trade-off between execution time and memory usage.

Both algorithms were implemented to preserve the relative order of equal values, making them stable sorting algorithms.

## Real-World Application

I used basketball player scores to demonstrate how sorting algorithms could organize sports statistics. Sorting these values allowed the scores to be displayed in an organized order and made it easier to compare player performance.

Based on the performance results, I determined that Merge Sort would be more suitable for processing large sports statistics databases, while Bubble Sort could be sufficient for smaller or already sorted datasets.

## Testing Results

Both sorting algorithms successfully sorted all datasets and handled all five edge cases. I also verified the performance test results using Python's built-in `sorted()` function.

The program completed successfully with exit code 0.