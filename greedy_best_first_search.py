"""My attempt at implementing greedy_best_first_search"""

def greedy_best_first_search(start, goal, graph, heuristic):
    frontier = [start]
    visited = set()
    parent = {start: None}

    while frontier:
    # find node in frontier with smallest h(n)
        best_node = frontier[0]
        for node in frontier:
            if heuristic[node] < heuristic[best_node]:
                best_node = node

        frontier.remove(best_node)


        if best_node == goal:
            # Reconstruct path
            path = []
            current = goal
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path

        visited.add(best_node)

        for neighbour in graph[best_node]:
            if neighbour not in visited and neighbour not in frontier:
                frontier.append(neighbour)
                parent[neighbour] = best_node

    return None


# a greedy best first search always goes to closest heuristic
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['F'],
    'D': ['E'],
    'E': ['F', 'G'],
    'F': ['G'],
    'G': ['H']
}

heuristic = {
    'A': 5,
    'B': 6,
    'C': 8,
    'D': 4,
    'E': 4,
    'F': 5,
    'G': 2,
    'H': 0
}

path = greedy_best_first_search('A', 'H', graph, heuristic)
print(path)