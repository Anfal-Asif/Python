from collections import deque

# Create graph using adjacency list
graph = {
    0: [1, 4],
    1: [0, 2, 3, 4],
    2: [1, 3],
    3: [1, 2, 4],
    4: [0, 1, 3]
}

# BFS Function
def BFS(graph, start):

    visited = set()

    queue = deque()

    # Mark starting node as visited
    visited.add(start)

    # Insert starting node into queue
    queue.append(start)

    print("BFS Traversal:")

    while queue:

        # Remove first node from queue
        node = queue.popleft()

        print(node, end=" ")

        # Visit all neighbours
        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(neighbour)


# Main Program
BFS(graph, 2)