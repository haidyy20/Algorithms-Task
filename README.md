# Wi-Fi Mesh Planner

A Python implementation of Kruskal's Minimum Spanning Tree (MST) algorithm using Disjoint Set Union (Union-Find) to connect Wi-Fi access points at minimum cable cost without forming cycles.

## How It Works
- Sorts candidate links by cable cost in ascending order.
- Uses `DisjointSet` (`find` with path compression and `union` by rank) to avoid cycles.
- Selects `V - 1` backbone links to connect all `V` access points with the lowest total cost.

## Run
```bash
python main.py