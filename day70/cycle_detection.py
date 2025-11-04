"""
Day 70: Cycle Detection in Graph
Program: Detect cycle in undirected graph
"""

class Graph:
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)
    
    def has_cycle(self):
        visited = set()
        
        def dfs(node, parent):
            visited.add(node)
            
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    if dfs(neighbor, node):
                        return True
                elif neighbor != parent:
                    return True
            
            return False
        
        for node in self.graph:
            if node not in visited:
                if dfs(node, -1):
                    return True
        
        return False

if __name__ == "__main__":
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(1, 2)
    g.add_edge(2, 0)  # Creates cycle
    
    print(f"Has cycle: {g.has_cycle()}")

