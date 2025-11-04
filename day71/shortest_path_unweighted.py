"""
Day 71: Shortest Path in Unweighted Graph
Program: Find shortest path using BFS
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
    
    def shortest_path(self, start, end):
        if start == end:
            return [start]
        
        visited = set()
        queue = [(start, [start])]
        visited.add(start)
        
        while queue:
            vertex, path = queue.pop(0)
            
            for neighbor in self.graph.get(vertex, []):
                if neighbor == end:
                    return path + [neighbor]
                
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        
        return None

if __name__ == "__main__":
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(3, 4)
    g.add_edge(2, 4)
    
    path = g.shortest_path(0, 4)
    print(f"Shortest path from 0 to 4: {path}")

