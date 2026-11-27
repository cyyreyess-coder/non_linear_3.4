"""Diagram 1: Binary Tree built from the last name REYES.
Labels: R, E1, Y, E2, S  (repeated letter E is labeled E1 and E2)
"""
from collections import deque


class Node:
    def __init__(self, label):
        self.label = label
        self.left = None
        self.right = None


def build_tree():
    """Algorithm 1.1: Build the Binary Tree."""
    root = Node("R")
    root.left = Node("E1")
    root.right = Node("Y")
    root.left.left = Node("E2")
    root.left.right = Node("S")
    return root


def bfs(root):
    """Algorithm 1.2: Breadth-First Search (level by level, using a queue)."""
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.label)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def dfs(node, result=None):
    """Algorithm 1.3: Depth-First Search (preorder: node, left, right)."""
    if result is None:
        result = []
    if node is None:
        return result
    result.append(node.label)
    dfs(node.left, result)
    dfs(node.right, result)
    return result


def to_letters(labels):
    """Drop the numbers so E1 and E2 both read as E."""
    return [label.rstrip("0123456789") for label in labels]


if __name__ == "__main__":
    tree = build_tree()
    bfs_order = bfs(tree)
    dfs_order = dfs(tree)
    print("Binary Tree BFS:", " - ".join(bfs_order), "->", " - ".join(to_letters(bfs_order)))
    print("Binary Tree DFS:", " - ".join(dfs_order), "->", " - ".join(to_letters(dfs_order)))
