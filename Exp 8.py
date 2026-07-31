from itertools import permutations

INF = float('inf')


# Function to reduce the matrix (used in Branch and Bound)
def reduce_matrix(matrix):
    reduced = [row[:] for row in matrix]
    size = len(reduced)
    reduction_cost = 0

    # Row reduction
    for i in range(size):
        minimum = min(reduced[i])

        if minimum != INF and minimum > 0:
            reduction_cost += minimum

            for j in range(size):
                if reduced[i][j] != INF:
                    reduced[i][j] -= minimum

    # Column reduction
    for j in range(size):
        minimum = min(reduced[i][j] for i in range(size))

        if minimum != INF and minimum > 0:
            reduction_cost += minimum

            for i in range(size):
                if reduced[i][j] != INF:
                    reduced[i][j] -= minimum

    return reduced, reduction_cost


# Function to find the optimal TSP tour using Brute Force
def tsp_brute_force(cost_matrix, n):
    remaining_cities = list(range(1, n))

    minimum_cost = INF
    best_tour = None

    # Generate all possible city orders
    for order in permutations(remaining_cities):
        tour = [0] + list(order) + [0]

        current_cost = 0
        for i in range(n):
            current_cost += cost_matrix[tour[i]][tour[i + 1]]

        if current_cost < minimum_cost:
            minimum_cost = current_cost
            best_tour = tour

    return best_tour, minimum_cost


# ---------------- Main Program ----------------

cost_matrix = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

cities = ['A', 'B', 'C', 'D', 'E']
number_of_cities = len(cost_matrix)

# Find the best tour
best_path, best_cost = tsp_brute_force(cost_matrix, number_of_cities)

# Display the cost matrix
print("5-City TSP Cost Matrix:\n")

print(f'{"":>4}', end="")
for city in cities:
    print(f"{city:>5}", end="")
print()

for i in range(number_of_cities):
    print(f"{cities[i]:>4}", end="")

    for value in cost_matrix[i]:
        if value == INF:
            print(f'{"INF":>5}', end="")
        else:
            print(f"{value:>5}", end="")
    print()

# Display optimal tour
print("\nOptimal Tour:")
print(" -> ".join(cities[i] for i in best_path))

print("\nMinimum Cost:", best_cost)

# Verify the path cost
print("\nPath Verification:")

for i in range(number_of_cities):
    start = best_path[i]
    end = best_path[i + 1]

    print(f"{cities[start]} -> {cities[end]} : Cost = {cost_matrix[start][end]}")
