<<<<<<< HEAD
import heapq

graph = {
    'A': [('B',2),('C',4)],
    'B': [('D',3)],
    'C': [('D',2)],
    'D': [('E',3)],
    'E': [('G',2)],
    'F': [('G',2)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 1,
    'F': 3,
    'G': 0
}

def astar(graph, start, goal):

    queue = [(0, start, [], 0)]
    visited = set()

    while queue:

        f, node, path, g = heapq.heappop(queue)

        if node in visited:
            continue

        path = path + [node]
        visited.add(node)

        if node == goal:
            return g, path

        for neighbor, weight in graph[node]:

            g_new = g + weight
            f_new = g_new + heuristic[neighbor]

            heapq.heappush(queue, (f_new, neighbor, path, g_new))

    return None


cost, path = astar(graph, 'A', 'G')

print("Jalur A*:", path)
=======
import heapq

graph = {
    'A': [('B',2),('C',4)],
    'B': [('D',3)],
    'C': [('D',2)],
    'D': [('E',3)],
    'E': [('G',2)],
    'F': [('G',2)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 1,
    'F': 3,
    'G': 0
}

def astar(graph, start, goal):

    queue = [(0, start, [], 0)]
    visited = set()

    while queue:

        f, node, path, g = heapq.heappop(queue)

        if node in visited:
            continue

        path = path + [node]
        visited.add(node)

        if node == goal:
            return g, path

        for neighbor, weight in graph[node]:

            g_new = g + weight
            f_new = g_new + heuristic[neighbor]

            heapq.heappush(queue, (f_new, neighbor, path, g_new))

    return None


cost, path = astar(graph, 'A', 'G')

print("Jalur A*:", path)
>>>>>>> 3976ec82cdb8ae37c3766832fd9246ed5fc5e472
print("Total Biaya:", cost)