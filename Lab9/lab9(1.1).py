def minimax(node, depth, maximizingPlayer):

    if depth == 0 or isinstance(node, int):
        return node

    if maximizingPlayer:
        maxEva = float('-inf')

        for child in node:
            eva = minimax(child, depth - 1, False)
            maxEva = max(maxEva, eva)

        return maxEva

    else:
        minEva = float('inf')

        for child in node:
            eva = minimax(child, depth - 1, True)
            minEva = min(minEva, eva)

        return minEva


tree = [
    [[-1, 4], [2, 6]],
    [[-3, -5], [0, 7]]
]

result = minimax(tree, 3, True)
print("Optimal value:", result)