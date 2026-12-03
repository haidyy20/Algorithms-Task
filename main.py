class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        return True


def plan_wifi_mesh(access_points, edges):
    num_nodes = len(access_points)
    sorted_edges = sorted(edges, key=lambda item: item[2])
    dsu = DisjointSet(num_nodes)
    backbone_links = []
    total_cost = 0

    for u, v, cost in sorted_edges:
        if dsu.union(u, v):
            backbone_links.append((access_points[u], access_points[v], cost))
            total_cost += cost
            if len(backbone_links) == num_nodes - 1:
                break

    return backbone_links, total_cost


def get_user_input():
    num_aps = int(input("Number of Access Points: "))
    access_points = []
    for i in range(num_aps):
        name = input(f"AP {i} name: ").strip()
        access_points.append(name)

    num_links = int(input("Number of candidate links: "))
    edges = []
    for _ in range(num_links):
        u = int(input("First AP index: "))
        v = int(input("Second AP index: "))
        cost = int(input("Cable cost: "))
        edges.append((u, v, cost))

    return access_points, edges


def print_complexity(num_nodes, num_edges):
    print("\nComplexity Analysis:")
    print("Time Complexity: O(E log E + E * alpha(V))")
    print(f"Space Complexity: O(V + E) for V={num_nodes}, E={num_edges}")


if __name__ == "__main__":
    aps, candidate_links = get_user_input()
    selected_links, min_cost = plan_wifi_mesh(aps, candidate_links)

    print("\nSelected Backbone Links:")
    for src, dst, cost in selected_links:
        print(f"{src} -- {dst} (Cost: {cost})")
    print(f"Total Minimum Cost: {min_cost}")
    print_complexity(len(aps), len(candidate_links))