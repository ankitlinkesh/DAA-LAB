import heapq


def dijkstra(graph, source):
    """
    Finds the shortest distance from the source vertex
    to all other vertices using Dijkstra's Algorithm.
    """

    n = len(graph)
    dist = [float('inf')] * n
    prev = [None] * n

    dist[source] = 0

    # Priority queue stores (distance, vertex)
    pq = [(0, source)]
    visited = set()

    while pq:
        current_dist, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        # Check all neighbouring vertices
        for neighbor, weight in graph[current]:
            new_dist = dist[current] + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))

    return dist, prev


def reconstruct_path(prev, source, target):
    """
    Reconstructs the shortest path
    from source to target.
    """

    path = []
    current = target

    while current is not None:
        path.append(current)
        current = prev[current]

    path.reverse()

    if path and path[0] == source:
        return path

    return []


# ---------------- Main Program ---------------- #

# Graph represented as an adjacency list
graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [(4, 3)],
    4: [(5, 2)],
    5: []
}

source = 0

# Run Dijkstra's Algorithm
dist, prev = dijkstra(graph, source)

# Display the results
print(f"\nShortest Paths from Vertex {source}\n")
print("{:<8} {:<10} {}".format("Vertex", "Distance", "Path"))
print("-" * 45)

for vertex in range(len(graph)):
    path = reconstruct_path(prev, source, vertex)

    if path:
        path_str = " -> ".join(map(str, path))
    else:
        path_str = "No Path"

    distance = dist[vertex] if dist[vertex] != float('inf') else "INF"

    print("{:<8} {:<10} {}".format(vertex, distance, path_str))