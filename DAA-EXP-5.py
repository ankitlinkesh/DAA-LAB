import random

# Global variable to count the number of comparisons
comparison_count = 0


def find_min_max_dc(arr, left, right):
    """Find minimum and maximum using Divide and Conquer."""
    global comparison_count

    # Only one element
    if left == right:
        return arr[left], arr[left]

    # Two elements
    if right == left + 1:
        comparison_count += 1

        if arr[left] < arr[right]:
            return arr[left], arr[right]
        else:
            return arr[right], arr[left]

    # Divide the array into two halves
    mid = (left + right) // 2

    left_min, left_max = find_min_max_dc(arr, left, mid)
    right_min, right_max = find_min_max_dc(arr, mid + 1, right)

    # Compare minimum values
    comparison_count += 1
    overall_min = left_min if left_min < right_min else right_min

    # Compare maximum values
    comparison_count += 1
    overall_max = left_max if left_max > right_max else right_max

    return overall_min, overall_max


def find_min_max_naive(arr):
    """Find minimum and maximum using the simple linear method."""
    minimum = arr[0]
    maximum = arr[0]
    comparisons = 0

    for value in arr[1:]:

        comparisons += 1
        if value < minimum:
            minimum = value

        comparisons += 1
        if value > maximum:
            maximum = value

    return minimum, maximum, comparisons


# -------------------------------
# Example Demonstration
# -------------------------------
sample = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

comparison_count = 0
minimum, maximum = find_min_max_dc(sample, 0, len(sample) - 1)
dc_comparisons = comparison_count

_, _, naive_comparisons = find_min_max_naive(sample)

print("Sample Array:", sample)
print("Minimum Value:", minimum)
print("Maximum Value:", maximum)
print("Divide & Conquer Comparisons:", dc_comparisons)
print("Naive Method Comparisons:", naive_comparisons)


# -------------------------------
# Performance Analysis
# -------------------------------
print("\nPerformance Comparison")
print("-" * 60)
print(f"{'Size':<10}{'D&C':<12}{'Naive':<12}{'3n/2 - 2':<15}")
print("-" * 60)

for size in [10, 100, 1000, 10000]:

    numbers = [random.randint(1, 10000) for _ in range(size)]

    comparison_count = 0
    find_min_max_dc(numbers, 0, len(numbers) - 1)
    dc = comparison_count

    _, _, naive = find_min_max_naive(numbers)

    expected = (3 * size) // 2 - 2

    print(f"{size:<10}{dc:<12}{naive:<12}{expected:<15}")