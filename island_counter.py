import numpy as np
from collections import deque

def count_islands_dfs(grid):
    if grid.size == 0:
        return 0
    
    rows, cols = grid.shape
    visited = np.zeros((rows, cols), dtype=bool)
    island_count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r, c] == 0 or visited[r, c]:
            return
        visited[r, c] = True
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r, c] == 1 and not visited[r, c]:
                dfs(r, c)
                island_count += 1

    return island_count


def count_islands_bfs(grid):
    if grid.size == 0:
        return 0

    rows, cols = grid.shape
    visited = np.zeros((rows, cols), dtype=bool)
    island_count = 0
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def bfs(start_r, start_c):
        queue = deque([(start_r, start_c)])
        visited[start_r, start_c] = True
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr, nc] == 1 and not visited[nr, nc]:
                    visited[nr, nc] = True
                    queue.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r, c] == 1 and not visited[r, c]:
                bfs(r, c)
                island_count += 1

    return island_count


if __name__ == "__main__":
    # 1 = Land, 0 = Water
    world_map = np.array([
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 1, 0, 1],
        [0, 0, 0, 1, 1],
        [1, 0, 1, 0, 0]
    ])

    print("Grid Map:")
    print(world_map)
    print(f"\nNumber of Islands (DFS): {count_islands_dfs(world_map)}")
    print(f"Number of Islands (BFS): {count_islands_bfs(world_map)}")