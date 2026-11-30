"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""
import random
import time

def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy to avoid modifying the original list
    arr = lst.copy()
    n = len(arr)

    # Perform multiple passes through the list
    for i in range(n - 1):

        # Track whether a swap occurred during the current pass
        swapped = False

        # Compare adjacent elements in the unsorted portion
        for j in range(n - i - 1):

            # Swap neighboring values if they are out of order
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Stop early if no swaps occurred during the pass
        if not swapped:
            break

    # Return the sorted copy of the list
    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case for an empty list or a single element list
    if len(lst) <= 1:
        return lst.copy()

    # Find the midpoint of the list
    mid = len(lst) // 2

    # Divide the list into left and right halves
    left = lst[:mid]
    right = lst[mid:]

    # Recursively sort both halves
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge the sorted halves and return the result
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # Create an empty list to store the merged values
    result = []

    # Initialize indexes for the left and right lists
    i = 0
    j = 0

    # Compare elements while both lists contain remaining values
    while i < len(left) and j < len(right):

        # Add the smaller value to the result list
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining values from the left list
    result.extend(left[i:])

    # Append any remaining values from the right list
    result.extend(right[j:])

    # Return the merged sorted list
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    # Create an unsorted list of basketball player scores
    scores1 = [25, 18, 32, 12, 21, 40, 15]

    # Display the original list
    print("Original player scores:", scores1)

    # Sort the scores using both sorting algorithms
    bubble_result1 = bubble_sort(scores1)
    merge_result1 = merge_sort(scores1)

    # Display the sorted results
    print("Bubble Sort:", bubble_result1)
    print("Merge Sort:", merge_result1)

    # Verify that both algorithms produce the same result
    print("Results match:", bubble_result1 == merge_result1)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    # Create a second list of basketball player scores
    scores2 = [28, 14, 35, 22, 14, 30, 8, 35]

    # Display the original list
    print("Original player scores:", scores2)

    # Sort the second dataset using both algorithms
    bubble_result2 = bubble_sort(scores2)
    merge_result2 = merge_sort(scores2)

    # Display and compare the sorted results
    print("Bubble Sort:", bubble_result2)
    print("Merge Sort:", merge_result2)
    print("Results match:", bubble_result2 == merge_result2)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Empty list
    # Both algorithms should return an empty list without errors
    empty_list = []

    print("\nEdge Case 1: Empty list")
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))

    # Edge Case 2: Already sorted list
    # Bubble Sort should stop early because no swaps are needed
    sorted_list = [10, 20, 30, 40, 50]

    print("\nEdge Case 2: Already sorted list")
    print("Bubble Sort:", bubble_sort(sorted_list))
    print("Merge Sort:", merge_sort(sorted_list))

    # Edge Case 3: Reverse sorted list
    # Both algorithms should rearrange the values in ascending order
    reverse_list = [50, 40, 30, 20, 10]

    print("\nEdge Case 3: Reverse sorted list")
    print("Bubble Sort:", bubble_sort(reverse_list))
    print("Merge Sort:", merge_sort(reverse_list))

    # Edge Case 4: Duplicate values
    # Both algorithms should preserve all duplicate values
    duplicate_list = [20, 10, 20, 30, 10]

    print("\nEdge Case 4: Duplicate values")
    print("Bubble Sort:", bubble_sort(duplicate_list))
    print("Merge Sort:", merge_sort(duplicate_list))

    # Edge Case 5: Single element list
    # No comparisons or swaps are necessary
    single_list = [25]

    print("\nEdge Case 5: Single element list")
    print("Bubble Sort:", bubble_sort(single_list))
    print("Merge Sort:", merge_sort(single_list))

    # ===============================
    # PERFORMANCE COMPARISON
    # ===============================

    print("\n=== PERFORMANCE COMPARISON ===")

    # Set a seed to make the randomly generated dataset reproducible
    random.seed(42)

    # Generate a large dataset of basketball player scores
    large_scores = [random.randint(0, 100) for _ in range(5000)]

    print("Dataset size:", len(large_scores))

    # Measure Bubble Sort execution time
    start = time.perf_counter()
    bubble_large = bubble_sort(large_scores)
    bubble_time = time.perf_counter() - start

    # Measure Merge Sort execution time
    start = time.perf_counter()
    merge_large = merge_sort(large_scores)
    merge_time = time.perf_counter() - start

    # Display the execution times
    print(f"Bubble Sort execution time: {bubble_time:.8f} seconds")
    print(f"Merge Sort execution time: {merge_time:.8f} seconds")

    # Verify that both algorithms produce the same sorted result
    print("Results match:", bubble_large == merge_large)

    # Verify that both results are correctly sorted
    print("Sorting verified:", bubble_large == merge_large == sorted(large_scores))




if __name__ == "__main__":
    main()