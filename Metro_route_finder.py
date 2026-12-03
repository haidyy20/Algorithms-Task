import heapq


def find_shortest_route(stations, edges, start_idx, end_idx):
    num_stations = len(stations)
    graph = [[] for _ in range(num_stations)]
    for u, v, weight in edges:
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    distances = [float("inf")] * num_stations
    previous = [-1] * num_stations
    distances[start_idx] = 0
    pq = [(0, start_idx)]

    while pq:
        current_dist, u = heapq.heappop(pq)
        if current_dist > distances[u]:
            continue
        if u == end_idx:
            break
        for v, weight in graph[u]:
            new_dist = current_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                previous[v] = u
                heapq.heappush(pq, (new_dist, v))

    if distances[end_idx] == float("inf"):
        return None, float("inf")

    path = []
    curr = end_idx
    while curr != -1:
        path.append(stations[curr])
        curr = previous[curr]
    path.reverse()

    return path, distances[end_idx]


def get_user_input():
    num_stations = int(input("Number of stations: "))
    stations = []
    for i in range(num_stations):
        name = input(f"Station {i} name: ").strip()
        stations.append(name)

    num_edges = int(input("Number of connections: "))
    edges = []
    for _ in range(num_edges):
        u = int(input("From station index: "))
        v = int(input("To station index: "))
        weight = int(input("Travel time or stops: "))
        edges.append((u, v, weight))

    start_idx = int(input("Start station index: "))
    end_idx = int(input("Destination station index: "))

    return stations, edges, start_idx, end_idx


def print_complexity(num_nodes, num_edges):
    print("\nComplexity Analysis:")
    print("Time Complexity: O((V + E) log V)")
    print(f"Space Complexity: O(V + E) for V={num_nodes}, E={num_edges}")


if __name__ == "__main__":
    stations, connections, start, end = get_user_input()
    route, total_cost = find_shortest_route(stations, connections, start, end)

    if route is None:
        print("\nNo route found between the selected stations.")
    else:
        print("\nBest Route:")
        print(" -> ".join(route))
        print(f"Total Time / Stops: {total_cost}")

    print_complexity(len(stations), len(connections))
