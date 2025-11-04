"""
Day 66: Graph Node
Program: Create and work with graph nodes
"""

class GraphNode:
    def __init__(self, val):
        self.val = val
        self.neighbors = []

def print_graph(node, visited=None):
    if visited is None:
        visited = set()
    
    if node.val in visited:
        return
    
    visited.add(node.val)
    neighbors_vals = [n.val for n in node.neighbors]
    print(f"Node {node.val}: neighbors = {neighbors_vals}")
    
    for neighbor in node.neighbors:
        if neighbor.val not in visited:
            print_graph(neighbor, visited)

if __name__ == "__main__":
    node1 = GraphNode(1)
    node2 = GraphNode(2)
    node3 = GraphNode(3)
    
    node1.neighbors = [node2, node3]
    node2.neighbors = [node1, node3]
    node3.neighbors = [node1, node2]
    
    print_graph(node1)

