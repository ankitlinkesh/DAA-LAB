import random
import time
import sys

# Increase recursion limit for large input sizes
sys.setrecursionlimit(20000)

# Global variable to count comparisons
comparison_count = 0


# ---------------- Partition Function ----------------
def partition(arr, low, high):
    global comparison_count

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        comparison_count += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# ---------------- Deterministic Quick Sort ----------------
def deterministic_quicksort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)

        deterministic_quicksort(arr, low, pivot_index - 1)
        deterministic_quicksort(arr, pivot_index + 1, high)


# ---------------- Randomized Quick Sort ----------------
def randomized_quicksort(arr, low, high):
    if low < high:
        # Choose a random pivot
        random_index = random.randint(low, high)
        arr[random_index], arr[high] = arr[high], arr[random_index]

        pivot_index = partition(arr, low, high)

        randomized_quicksort(arr, low, pivot_index - 1)
        randomized_quicksort(arr, pivot_index + 1, high)


# ---------------- Function to Measure Performance ----------------
def run_test(sort_function, data):
    global comparison_count

    test_array = data.copy()
    comparison_count = 0

    start_time = time.perf_counter()

    sort_function(test_array, 0, len(test_array) - 1)

    end_time = time.perf_counter()

    elapsed_time = (end_time - start_time) * 1000

    return comparison_count, elapsed_time


# ---------------- Main Program ----------------
N = 5000

test_cases = {
    "Random": [random.randint(1, 100000) for _ in range(N)],
    "Sorted": list(range(N)),
    "Reverse": list(range(N, 0, -1)),
    "Nearly Sorted": list(range(N))
}

# Shuffle a few elements in the nearly sorted array
nearly_sorted = test_cases["Nearly Sorted"]

for _ in range(N // 20):
    i = random.randint(0, N - 1)
    j = random.randint(0, N - 1)

    nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

# Print table heading
print(
    f'{"Input Type":<16}'
    f'{"DQS Comparisons":>20}'
    f'{"DQS Time(ms)":>18}'
    f'{"RQS Comparisons":>20}'
    f'{"RQS Time(ms)":>18}'
)

print("-" * 92)

# Run both algorithms on each test case
for case_name, array in test_cases.items():

    dqs_comparisons, dqs_time = run_test(
        deterministic_quicksort,
        array
    )

    rqs_comparisons, rqs_time = run_test(
        randomized_quicksort,
        array
    )

    print(
        f"{case_name:<16}"
        f"{dqs_comparisons:>20}"
        f"{dqs_time:>18.2f}"
        f"{rqs_comparisons:>20}"
        f"{rqs_time:>18.2f}"
    )
