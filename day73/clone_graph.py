"""
Day 73: Clone Graph
Program: Deep copy an undirected graph
"""

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def clone_graph(node):
    if not node:
        return None
    
    node_map = {}
    
    def clone(node):
        if node.val in node_map:
            return node_map[node.val]
        
        copy = Node(node.val)
        node_map[node.val] = copy
        
        for neighbor in node.neighbors:
            copy.neighbors.append(clone(neighbor))
        
        return copy
    
    return clone(node)

if __name__ == "__main__":
    node1 = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)
    
    node1.neighbors = [node2, node4]
    node2.neighbors = [node1, node3]
    node3.neighbors = [node2, node4]
    node4.neighbors = [node1, node3]
    
    cloned = clone_graph(node1)
    print(f"Original node1 neighbors: {[n.val for n in node1.neighbors]}")
    print(f"Cloned node1 neighbors: {[n.val for n in cloned.neighbors]}")

