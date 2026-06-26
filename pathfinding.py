"""
A* and Greedy Best-First Search (GBFS) for Hospital Pathfinding
================================================================
Finds the nearest hospital on a 10x10 grid map using two algorithms.

Grid Layout:
  - 0 = walkable cell
  - X = obstacle (wall/building)
  - H = hospital
  - P = patient (starting position)

A* Algorithm:
  - Uses f(n) = g(n) + h(n)
  - g(n) = actual cost from start to n
  - h(n) = Manhattan distance heuristic to goal
  - Guarantees the SHORTEST path

GBFS Algorithm:
  - Uses only h(n) = Manhattan distance heuristic
  - Greedy — always moves toward goal
  - FASTER but NOT guaranteed to find shortest path
"""

import heapq
from data.dataset import GRID_SIZE, HOSPITALS, OBSTACLES


OBSTACLE_SET = set(tuple(o) for o in OBSTACLES)


def manhattan(a: tuple, b: tuple) -> int:
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(pos: tuple) -> list[tuple]:
    """Return valid neighboring cells (up, down, left, right)."""
    r, c = pos
    neighbors = []
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE:
            if (nr, nc) not in OBSTACLE_SET:
                neighbors.append((nr, nc))
    return neighbors


def a_star(start: tuple, goal: tuple) -> dict:
    """
    A* Search — finds the optimal shortest path from start to goal.

    Priority queue entries: (f_score, g_score, position, path)
    """
    start, goal = tuple(start), tuple(goal)
    open_set = []
    heapq.heappush(open_set, (manhattan(start, goal), 0, start, [start]))

    visited = set()
    nodes_expanded = 0
    all_visited = []  # track exploration order for visualization

    while open_set:
        f, g, current, path = heapq.heappop(open_set)

        if current in visited:
            continue
        visited.add(current)
        all_visited.append(list(current))
        nodes_expanded += 1

        if current == goal:
            return {
                "found": True,
                "path": [list(p) for p in path],
                "path_length": len(path) - 1,
                "nodes_expanded": nodes_expanded,
                "visited": all_visited,
                "algorithm": "A*",
                "cost": g,
            }

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                new_g = g + 1
                new_f = new_g + manhattan(neighbor, goal)
                heapq.heappush(open_set, (new_f, new_g, neighbor, path + [neighbor]))

    return {"found": False, "path": [], "nodes_expanded": nodes_expanded,
            "algorithm": "A*", "visited": all_visited}


def gbfs(start: tuple, goal: tuple) -> dict:
    """
    Greedy Best-First Search — uses only the heuristic h(n).
    Faster than A* but may not find the optimal path.

    Priority queue entries: (h_score, position, path)
    """
    start, goal = tuple(start), tuple(goal)
    open_set = []
    heapq.heappush(open_set, (manhattan(start, goal), start, [start]))

    visited = set()
    nodes_expanded = 0
    all_visited = []

    while open_set:
        h, current, path = heapq.heappop(open_set)

        if current in visited:
            continue
        visited.add(current)
        all_visited.append(list(current))
        nodes_expanded += 1

        if current == goal:
            return {
                "found": True,
                "path": [list(p) for p in path],
                "path_length": len(path) - 1,
                "nodes_expanded": nodes_expanded,
                "visited": all_visited,
                "algorithm": "GBFS",
                "cost": len(path) - 1,
            }

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                heapq.heappush(open_set, (manhattan(neighbor, goal), neighbor, path + [neighbor]))

    return {"found": False, "path": [], "nodes_expanded": nodes_expanded,
            "algorithm": "GBFS", "visited": all_visited}


def find_hospitals(patient_pos: list) -> dict:
    """
    Run A* and GBFS to find all hospitals, sorted by distance.

    Args:
        patient_pos: [row, col] of patient on the grid

    Returns:
        dict with results for each hospital from both algorithms
    """
    start = tuple(patient_pos)
    results = []

    for hospital in HOSPITALS:
        goal = tuple(hospital["pos"])
        astar_result = a_star(start, goal)
        gbfs_result = gbfs(start, goal)

        straight_dist = manhattan(start, goal)

        results.append({
            "name": hospital["name"],
            "pos": hospital["pos"],
            "straight_distance": straight_dist,
            "astar": astar_result,
            "gbfs": gbfs_result,
            "comparison": {
                "astar_steps": astar_result.get("path_length", 999),
                "gbfs_steps": gbfs_result.get("path_length", 999),
                "astar_nodes": astar_result.get("nodes_expanded", 0),
                "gbfs_nodes": gbfs_result.get("nodes_expanded", 0),
                "optimal": astar_result.get("path_length", 999) <= gbfs_result.get("path_length", 999),
                "step_diff": abs(
                    astar_result.get("path_length", 0) -
                    gbfs_result.get("path_length", 0)
                ),
            }
        })

    # Sort by A* path length (true shortest path)
    results.sort(key=lambda x: x["astar"].get("path_length", 999))

    nearest = results[0]

    return {
        "patient_pos": list(patient_pos),
        "hospitals": results,
        "nearest": nearest,
        "grid_size": GRID_SIZE,
        "obstacles": OBSTACLES,
        "hospital_positions": [h["pos"] for h in HOSPITALS],
        "summary": {
            "nearest_name": nearest["name"],
            "astar_steps": nearest["astar"].get("path_length"),
            "gbfs_steps": nearest["gbfs"].get("path_length"),
            "astar_explored": nearest["astar"].get("nodes_expanded"),
            "gbfs_explored": nearest["gbfs"].get("nodes_expanded"),
        }
    }
