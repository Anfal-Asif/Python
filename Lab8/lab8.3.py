import heapq

# Initial state
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Calculate misplaced tiles
def heuristic(state):

    count = 0

    for i in range(9):

        if state[i] != 0 and state[i] != goal[i]:
            count += 1

    return count


# Find possible next states
def get_neighbors(state):

    neighbors = []

    # Find position of empty space
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    # Possible movements: Up, Down, Left, Right
    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in moves:

        new_row = row + dr
        new_col = col + dc

        # Check grid boundaries
        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_pos = new_row * 3 + new_col

            # Create a new state
            new_state = list(state)

            # Swap empty space with neighbour
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# A* Search
def a_star(start, goal):

    # Priority queue: (f, g, state)
    open_list = [(heuristic(start), 0, start)]

    # Store actual costs
    g_cost = {start: 0}

    # Store parent states
    parent = {}

    while open_list:

        f, cost, current = heapq.heappop(open_list)

        # Ignore old entries
        if cost != g_cost[current]:
            continue

        # Check goal
        if current == goal:

            path = []
            state = current

            while state in parent:
                path.append(state)
                state = parent[state]

            path.append(start)
            path.reverse()

            print("Solution Found!")
            print("Total Moves:", len(path) - 1)

            for step in range(len(path)):

                print("\nStep", step)

                for i in range(0, 9, 3):
                    print(path[step][i:i+3])

            return

        # Generate neighbouring states
        for neighbour in get_neighbors(current):

            new_cost = cost + 1

            if new_cost < g_cost.get(neighbour, float('inf')):

                g_cost[neighbour] = new_cost
                parent[neighbour] = current

                f_cost = new_cost + heuristic(neighbour)

                heapq.heappush(
                    open_list,
                    (f_cost, new_cost, neighbour)
                )

    print("No solution found!")


# Run program
a_star(start, goal)