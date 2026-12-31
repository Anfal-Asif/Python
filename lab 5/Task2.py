from collections import deque

# Create tree using dictionary
graph = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'F': [],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'K': ['N', 'M'],
    'J': [],
    'G': [],
    'C': [],
    'H': [],
    'I': ['L'],
    'N': [],
    'M': [],
    'L': []
}

# BFS Function
def BFS(graph, start, goal):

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

        # Check if goal is found
        if node == goal:

            print("\nGoal Node Found:", goal)

            return

        # Visit all neighbours
        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(neighbour)

    print("\nGoal Node Not Found!")


# Main Program
BFS(graph, 'A', 'G')