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

    # Stop searching if depth limit is reached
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


# Main Program
start = 'A'
goal = 'G'
depth_limit = 2

print("Depth Limited Search:")
result = DLS(graph, start, goal, depth_limit, [])

if result:
    print("\nGoal Found!")
    print("Path:", " -> ".join(result))
else:
    print("\nGoal Not Found!")