import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(root, title=""):
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def make_color(step: int, total: int) -> str:
    """Interpolate from dark blue to light blue based on visit order."""
    t = step / max(total - 1, 1)
    r = int(13 + t * (200 - 13))
    g = int(27 + t * (220 - 27))
    b = int(142 + t * (255 - 142))
    return f"#{r:02X}{g:02X}{b:02X}"


def collect_all_nodes(root) -> list:
    """Collect all nodes using BFS to count total (for color scaling)."""
    nodes = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            nodes.append(node)
            queue.append(node.left)
            queue.append(node.right)
    return nodes


def reset_colors(root, color="skyblue"):
    for node in collect_all_nodes(root):
        node.color = color


def dfs(root) -> None:
    """Depth-first traversal using a stack; colors nodes dark -> light."""
    all_nodes = collect_all_nodes(root)
    total = len(all_nodes)
    visited_ids = set()
    stack = [root]
    step = 0

    while stack:
        node = stack.pop()
        if node.id not in visited_ids:
            visited_ids.add(node.id)
            node.color = make_color(step, total)
            step += 1
            # Push right first so left is processed first
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)

    draw_tree(root, "DFS - depth-first (stack), dark -> light")


def bfs(root) -> None:
    """Breadth-first traversal using a queue; colors nodes dark -> light."""
    all_nodes = collect_all_nodes(root)
    total = len(all_nodes)
    visited_ids = set()
    queue = deque([root])
    step = 0

    while queue:
        node = queue.popleft()
        if node.id not in visited_ids:
            visited_ids.add(node.id)
            node.color = make_color(step, total)
            step += 1
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    draw_tree(root, "BFS - breadth-first (queue), dark -> light")


def build_tree() -> Node:
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    return root


if __name__ == "__main__":
    tree = build_tree()
    dfs(tree)

    reset_colors(tree)
    bfs(tree)
