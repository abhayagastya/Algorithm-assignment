from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def fill_order(self, v, visited, stack):
        visited.add(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.fill_order(neighbour, visited, stack)
        stack.append(v)

    def get_transpose(self):
        g = Graph(self.V)
        for i in self.graph:
            for j in self.graph[i]:
                g.add_edge(j, i)
        return g

    def dfs(self, v, visited, component):
        visited.add(v)
        component.append(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.dfs(neighbour, visited, component)

    def find_sccs(self):
        stack = []
        visited = set()

        # Step 1: Fill vertices in stack according to finishing times
        for vertex in self.V:
            if vertex not in visited:
                self.fill_order(vertex, visited, stack)

        # Step 2: Create transpose graph
        transpose = self.get_transpose()

        # Step 3: Process vertices in order defined by stack
        visited.clear()
        sccs = []

        while stack:
            v = stack.pop()
            if v not in visited:
                component = []
                transpose.dfs(v, visited, component)
                sccs.append(component)

        return sccs


# Create graph
vertices = ['a','b','c','d','e','f','g','h']
g = Graph(vertices)

g.add_edge('a', 'b')
g.add_edge('b', 'c')
g.add_edge('c', 'a')

g.add_edge('b', 'd')
g.add_edge('c', 'd')

g.add_edge('d', 'e')
g.add_edge('e', 'f')
g.add_edge('f', 'd')

g.add_edge('f', 'g')
g.add_edge('g', 'h')

# Find SCCs
sccs = g.find_sccs()

for comp in sccs:
    comp.sort()

print("Strongly Connected Components:")
for i, comp in enumerate(sccs, 1):
    print(f"SCC {i}: {comp}")

# Save results to file
with open("scc_results.txt", "w") as f:
    f.write("Strongly Connected Components:\n")
    for i, comp in enumerate(sccs, 1):
        f.write(f"SCC {i}: {comp}\n")

print("\nResults saved to scc_results.txt")