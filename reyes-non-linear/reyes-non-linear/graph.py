"""Diagram 2: Graph built from the last name REYES.
Vertices: R, E1, Y, E2, S
Edges: R-E1, R-Y, E1-E2, Y-E2, E2-S  (undirected; R-E1-E2-Y is a cycle)
"""
from collections import deque

VERTICES = ["R", "E1", "Y", "E2", "S"]
EDGES = [("R", "E1"), ("R", "Y"), ("E1", "E2"), ("Y", "E2"), ("E2", "S")]


def build_graph():
    """Algorithm 2.1: Build the Graph as an adjacency list."""
    graph = {v: [] for v in VERTICES}
    for u, v in EDGES:
        graph[u].append(v)
        graph[v].append(u)
    return graph


def bfs(graph, start):
    """Algorithm 2.2: Breadth-First Search (neighbors in alphabetical order)."""
    visited = {start}
    queue = deque([start])
    result = []
    while queue:
        vertex = queue.popleft()
        result.append(vertex)
        for neighbor in sorted(graph[vertex]):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result


def dfs(graph, vertex, visited=None, result=None):
    """Algorithm 2.3: Depth-First Search (neighbors in alphabetical order)."""
    if visited is None:
        visited = set()
    if result is None:
        result = []
    visited.add(vertex)
    result.append(vertex)
    for neighbor in sorted(graph[vertex]):
        if neighbor not in visited:
            dfs(graph, neighbor, visited, result)
    return result


def to_letters(labels):
    return [label.rstrip("0123456789") for label in labels]


if __name__ == "__main__":
    g = build_graph()
    print("Adjacency list:")
    for v in VERTICES:
        print(f"  {v}: {', '.join(g[v])}")
    bfs_order = bfs(g, "R")
    dfs_order = dfs(g, "R")
    print("Graph BFS:", " - ".join(bfs_order), "->", " - ".join(to_letters(bfs_order)))
    print("Graph DFS:", " - ".join(dfs_order), "->", " - ".join(to_letters(dfs_order)))
