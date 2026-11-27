r"""Assessment 3.5/3.6: DFS Methods in Tree (Preorder, Inorder, Postorder).
Binary tree built from the name CYRIL REYES.
Repeated letters are labeled: C, Y1, R1, I, L, R2, E1, Y2, E2, S

            C
        /       \
      Y1         R1
     /  \       /  \
    I    L     R2   E1
   / \  /
 Y2  E2 S
"""


class Node:
    def __init__(self, label):
        self.label = label
        self.left = None
        self.right = None


def build_tree():
    """Build the binary tree level by level, left to right."""
    root = Node("C")
    root.left = Node("Y1")
    root.right = Node("R1")
    root.left.left = Node("I")
    root.left.right = Node("L")
    root.right.left = Node("R2")
    root.right.right = Node("E1")
    root.left.left.left = Node("Y2")
    root.left.left.right = Node("E2")
    root.left.right.left = Node("S")
    return root


def preorder(node, result=None):
    """Root -> Left -> Right"""
    if result is None:
        result = []
    if node is None:
        return result
    result.append(node.label)
    preorder(node.left, result)
    preorder(node.right, result)
    return result


def inorder(node, result=None):
    """Left -> Root -> Right"""
    if result is None:
        result = []
    if node is None:
        return result
    inorder(node.left, result)
    result.append(node.label)
    inorder(node.right, result)
    return result


def postorder(node, result=None):
    """Left -> Right -> Root"""
    if result is None:
        result = []
    if node is None:
        return result
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.label)
    return result


def to_letters(labels):
    """Drop the numbers so Y1/Y2 read as Y, etc."""
    return [label.rstrip("0123456789") for label in labels]


if __name__ == "__main__":
    tree = build_tree()
    for name, method in (("Preorder ", preorder), ("Inorder  ", inorder), ("Postorder", postorder)):
        order = method(tree)
        print(f"{name}: {', '.join(order)}")
        print(f"{'':9}  Letters: {' - '.join(to_letters(order))}")
