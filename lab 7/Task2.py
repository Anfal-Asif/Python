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


# Depth Limited Search Function
def DLS(graph, node, goal, limit, path):

    print(node, end=" ")

    # Check if goal is found
    if node == goal:
        return path + [node]

    # Stop at depth limit
    if limit <= 0:
        return None

    # Visit neighbours
    for neighbour in graph[node]:

        result = DLS(
            graph,
            neighbour,
            goal,
            limit - 1,
            path + [node]
        )

        if result is not None:
            return result

    return None


# Iterative Deepening Search Function
def IDDFS(graph, start, goal, max_depth):

    print("Iterative Deepening Search:")

    # Increase depth limit one by one
    for depth in range(max_depth + 1):

        print("\nDepth Limit:", depth)
        print("Traversal:", end=" ")

        result = DLS(graph, start, goal, depth, [])

        if result is not None:

            print("\nGoal Found!")

            print("Path:", " -> ".join(result))

            return result

    print("\nGoal Not Found!")
    return None


# Main Program
start = 'A'
goal = 'G'
max_depth = 5

IDDFS(graph, start, goal, max_depth)