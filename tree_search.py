"""
BFS and DFS on Symptom Decision Tree
======================================
Traverses a tree of symptom groups to explain the diagnostic reasoning.

Tree Structure:
    Root: "Patient Symptoms"
    ├── Respiratory  (group node)
    │   ├── Fever
    │   ├── Cough
    │   └── ...
    ├── Neurological (group node)
    │   └── ...
    └── Digestive    (group node)
        └── ...

BFS: Level-by-level traversal — checks all groups before drilling into symptoms
DFS: Depth-first — fully explores one group before moving to the next
"""

from collections import deque
from data.dataset import SYMPTOM_GROUPS, SYMPTOM_LABELS


def build_symptom_tree(selected_symptoms: list[str]) -> dict:
    """
    Build a tree structure from the patient's selected symptoms.
    Only groups that have at least one selected symptom are included.
    """
    root = {
        "id": "root",
        "label": "Patient Symptoms",
        "depth": 0,
        "children": []
    }

    for group_name, group_symptoms in SYMPTOM_GROUPS.items():
        matched = [s for s in group_symptoms if s in selected_symptoms]
        if matched:
            group_node = {
                "id": group_name,
                "label": group_name,
                "depth": 1,
                "children": [
                    {
                        "id": s,
                        "label": SYMPTOM_LABELS.get(s, s),
                        "depth": 2,
                        "children": []
                    }
                    for s in matched
                ]
            }
            root["children"].append(group_node)

    return root


def bfs_traversal(tree: dict) -> list[dict]:
    """
    Breadth-First Search traversal of the symptom tree.

    Visits nodes level by level:
      Level 0: Root
      Level 1: All symptom groups
      Level 2: All individual symptoms

    This mirrors how a doctor might first assess ALL body systems
    broadly before diving into specific symptoms.
    """
    visited = []
    queue = deque([tree])

    while queue:
        node = queue.popleft()
        visited.append({
            "id": node["id"],
            "label": node["label"],
            "depth": node["depth"],
            "type": "group" if node["depth"] == 1 else ("root" if node["depth"] == 0 else "symptom")
        })
        for child in node["children"]:
            queue.append(child)

    return visited


def dfs_traversal(tree: dict) -> list[dict]:
    """
    Depth-First Search traversal of the symptom tree.

    Visits nodes by going deep into each branch first:
      Root → Respiratory → fever → cough → ... → Neurological → headache → ...

    This mirrors how a doctor might fully explore one symptom chain
    (e.g., all respiratory symptoms) before moving to the next system.
    """
    visited = []

    def dfs(node):
        visited.append({
            "id": node["id"],
            "label": node["label"],
            "depth": node["depth"],
            "type": "group" if node["depth"] == 1 else ("root" if node["depth"] == 0 else "symptom")
        })
        for child in node["children"]:
            dfs(child)

    dfs(tree)
    return visited


def run_tree_search(selected_symptoms: list[str]) -> dict:
    """
    Run both BFS and DFS on the symptom tree and return results.
    """
    tree = build_symptom_tree(selected_symptoms)

    bfs_result = bfs_traversal(tree)
    dfs_result = dfs_traversal(tree)

    # Explanation of difference
    bfs_order = [n["label"] for n in bfs_result]
    dfs_order = [n["label"] for n in dfs_result]

    groups_in_tree = [n for n in bfs_result if n["type"] == "group"]
    symptoms_in_tree = [n for n in bfs_result if n["type"] == "symptom"]

    return {
        "tree": tree,
        "bfs": {
            "traversal": bfs_result,
            "order": bfs_order,
            "total_nodes": len(bfs_result),
            "explanation": (
                "BFS visits all symptom groups first (level 1), "
                "then all individual symptoms (level 2). "
                "This ensures broad coverage before deep analysis."
            )
        },
        "dfs": {
            "traversal": dfs_result,
            "order": dfs_order,
            "total_nodes": len(dfs_result),
            "explanation": (
                "DFS dives completely into one symptom group before moving on. "
                "This traces a full diagnostic chain for each body system."
            )
        },
        "stats": {
            "total_groups": len(groups_in_tree),
            "total_symptoms": len(symptoms_in_tree),
            "selected_count": len(selected_symptoms),
        }
    }
