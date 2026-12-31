import heapq

# Graph with distances between cities
graph = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151),
              ('Fagaras', 99), ('Rimnicu', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [('Drobeta', 120), ('Rimnicu', 146),
                ('Pitesti', 138)],
    'Rimnicu': [('Sibiu', 80), ('Craiova', 146),
                ('Pitesti', 97)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [('Rimnicu', 97), ('Craiova', 138),
                ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101),
                  ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [('Bucharest', 85), ('Hirsova', 98),
                 ('Vaslui', 142)],
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    'Eforie': [('Hirsova', 86)],
    'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    'Neamt': [('Iasi', 87)]
}

# Heuristic values
h = {
    'Arad': 366, 'Zerind': 374, 'Oradea': 380,
    'Sibiu': 253, 'Timisoara': 329, 'Lugoj': 244,
    'Mehadia': 241, 'Drobeta': 242, 'Craiova': 160,
    'Rimnicu': 193, 'Fagaras': 176, 'Pitesti': 100,
    'Bucharest': 0, 'Giurgiu': 77, 'Urziceni': 80,
    'Hirsova': 151, 'Eforie': 161, 'Vaslui': 199,
    'Iasi': 226, 'Neamt': 234
}

def a_star(start, goal):

    # Priority queue: (f value, actual cost, city)
    open_list = [(h[start], 0, start)]

    # Actual costs
    g_cost = {start: 0}

    # Parent of each city
    parent = {}

    while open_list:

        f, cost, current = heapq.heappop(open_list)

        # Ignore old entries
        if cost != g_cost[current]:
            continue

        # Goal test
        if current == goal:

            path = []
            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("Shortest Path:", path)
            print("Total Cost:", cost)
            return

        # Explore neighbours
        for neighbour, distance in graph[current]:

            new_cost = cost + distance

            # Check if better path is found
            if new_cost < g_cost.get(neighbour, float('inf')):

                g_cost[neighbour] = new_cost
                parent[neighbour] = current

                f_cost = new_cost + h[neighbour]

                heapq.heappush(
                    open_list,
                    (f_cost, new_cost, neighbour)
                )

    print("Goal not found!")


# Main program
start = 'Arad'
goal = 'Bucharest'

a_star(start, goal)