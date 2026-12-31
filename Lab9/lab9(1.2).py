def minimax(node, depth, maximizingPlayer, alpha, beta):

    # Base condition
    if depth == 0 or isinstance(node, int):
        return node

    if maximizingPlayer:
        bestVal = float('-inf')

        for child in node:
            value = minimax(child, depth - 1, False, alpha, beta)

            bestVal = max(bestVal, value)
            alpha = max(alpha, bestVal)

            if beta <= alpha:
                break

        return bestVal

    else:
        bestVal = float('inf')

        for child in node:
            value = minimax(child, depth - 1, True, alpha, beta)

            bestVal = min(bestVal, value)
            beta = min(beta, bestVal)

            if beta <= alpha:
                break

        return bestVal


# Game Tree
tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

# Function Call
result = minimax(
    tree, 3, True,
    float('-inf'),
    float('inf')
)

print("Optimal value:", result)