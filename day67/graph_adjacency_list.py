"""
Day 67: Graph using Adjacency List
Program: Represent graph using adjacency list
"""

class Graph:
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, u, v, directed=False):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)
        
        if not directed:
            if v not in self.graph:
                self.graph[v] = []
            self.graph[v].append(u)
    
    def display(self):
        for vertex in self.graph:
            print(f"{vertex}: {self.graph[vertex]}")

if __name__ == "__main__":
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    g.display()

