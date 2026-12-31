# Create graph using dictionary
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

# DFS Function using Stack
def DFS(graph, start, goal):

    visited = set()

    # Create an empty stack
    stack = []

    # Insert starting node
    stack.append(start)

    print("DFS Traversal:")

    while stack:

        # Remove the last element from stack
        node = stack.pop()

        # Check if node is already visited
        if node not in visited:

            visited.add(node)

            print(node, end=" ")

            # Check if goal is found
            if node == goal:

                print("\nGoal Node Found:", goal)

                return

            # Push neighbours in reverse order
            for neighbour in reversed(graph[node]):

                if neighbour not in visited:

                    stack.append(neighbour)

    print("\nGoal Node Not Found!")


# Main Program
DFS(graph, 'A', 'G')