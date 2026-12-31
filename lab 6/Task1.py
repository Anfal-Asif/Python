# Create graph using dictionary
graph = {
    1: [2, 7, 8],
    2: [3, 6],
    3: [4, 5],
    4: [],
    5: [],
    6: [],
    7: [],
    8: [9, 12],
    9: [10, 11],
    10: [],
    11: [],
    12: []
}

# DFS Function using Recursion
def DFS(graph, node, visited):

    # Mark node as visited
    visited.add(node)

    # Print current node
    print(node, end=" ")

    # Visit all neighbours
    for neighbour in graph[node]:

        if neighbour not in visited:

            DFS(graph, neighbour, visited)


# Main Program
visited = set()

print("DFS Traversal:")

DFS(graph, 1, visited)