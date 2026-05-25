import heapq


def dijkstra(graph: dict, start: str) -> dict:
    # Initialize distances to all vertices as infinity
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0

    # Min-heap: (distance, vertex)
    heap = [(0, start)]

    while heap:
        current_dist, current_vertex = heapq.heappop(heap)

        # Skip if we already found a shorter path
        if current_dist > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances


if __name__ == "__main__":
    # Weighted directed graph as adjacency dict
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"D": 5, "E": 1},
        "C": {"B": 1, "D": 8, "E": 5},
        "D": {"F": 2},
        "E": {"D": 2, "F": 6},
        "F": {},
    }

    start = "A"
    result = dijkstra(graph, start)

    print(f"Shortest distances from '{start}':")
    for vertex, dist in sorted(result.items()):
        print(f"  {start} -> {vertex}: {dist}")
