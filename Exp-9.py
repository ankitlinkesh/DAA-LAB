# Efficient Bin Packing using Approximation Algorithms

import math


# ---------------- First Fit Algorithm ----------------
def first_fit(items, capacity=1.0):
    remaining_space = []      # Stores free space left in each bin
    bin_contents = []         # Stores items inside each bin

    for item in items:
        placed = False

        # Try to place the item in an existing bin
        for i in range(len(remaining_space)):
            if remaining_space[i] >= item:
                remaining_space[i] -= item
                bin_contents[i].append(item)
                placed = True
                break

        # If no suitable bin is found, create a new one
        if not placed:
            remaining_space.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# ---------------- First Fit Decreasing ----------------
def first_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)
    return first_fit(sorted_items, capacity)


# ---------------- Best Fit Decreasing ----------------
def best_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)

    remaining_space = []
    bin_contents = []

    for item in sorted_items:
        best_bin = -1
        smallest_space_left = float('inf')

        # Find the bin that leaves the least unused space
        for i in range(len(remaining_space)):
            if remaining_space[i] >= item:
                unused_space = remaining_space[i] - item

                if unused_space < smallest_space_left:
                    smallest_space_left = unused_space
                    best_bin = i

        # Place item in the best bin if available
        if best_bin != -1:
            remaining_space[best_bin] -= item
            bin_contents[best_bin].append(item)
        else:
            # Create a new bin
            remaining_space.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# ---------------- Display Function ----------------
def display_bins(title, bins):
    print(f"\n{title}")
    print(f"Number of Bins Used: {len(bins)}\n")

    for index, current_bin in enumerate(bins, start=1):
        used_space = sum(current_bin)
        progress_bar = "#" * int(used_space * 20)

        print(
            f"Bin {index}: "
            f"{[round(item, 1) for item in current_bin]} "
            f"| Used = {used_space:.1f} "
            f"[{progress_bar:<20}]"
        )


# ---------------- Main Program ----------------
items = [0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5]
capacity = 1.0

# Calculate the theoretical minimum number of bins
lower_bound = math.ceil(sum(items) / capacity)

print("Items:", items)
print("Bin Capacity:", capacity)
print("Total Size of Items:", sum(items))
print("Lower Bound on Number of Bins:", lower_bound)

# Apply approximation algorithms
ff_bins = first_fit(items, capacity)
ffd_bins = first_fit_decreasing(items, capacity)
bfd_bins = best_fit_decreasing(items, capacity)

# Display results
display_bins("First Fit (FF)", ff_bins)
display_bins("First Fit Decreasing (FFD)", ffd_bins)
display_bins("Best Fit Decreasing (BFD)", bfd_bins)

# Final comparison
print("\nSummary")
print("-" * 40)
print(f"Lower Bound           : {lower_bound}")
print(f"First Fit             : {len(ff_bins)} bins")
print(f"First Fit Decreasing  : {len(ffd_bins)} bins")
print(f"Best Fit Decreasing   : {len(bfd_bins)} bins")
