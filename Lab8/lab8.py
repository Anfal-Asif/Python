import heapq

# Graph of cities
graph = {
    'Arad': ['Zerind', 'Sibiu', 'Timisoara'],
    'Zerind': ['Arad', 'Oradea'],
    'Oradea': ['Zerind', 'Sibiu'],
    'Sibiu': ['Arad', 'Oradea', 'Fagaras', 'Rimnicu'],
    'Timisoara': ['Arad', 'Lugoj'],
    'Lugoj': ['Timisoara', 'Mehadia'],
    'Mehadia': ['Lugoj', 'Drobeta'],
    'Drobeta': ['Mehadia', 'Craiova'],
    'Craiova': ['Drobeta', 'Rimnicu', 'Pitesti'],
    'Rimnicu': ['Sibiu', 'Craiova', 'Pitesti'],
    'Fagaras': ['Sibiu', 'Bucharest'],
    'Pitesti': ['Rimnicu', 'Craiova', 'Bucharest'],
    'Bucharest': ['Fagaras', 'Pitesti', 'Giurgiu', 'Urziceni'],
    'Giurgiu': ['Bucharest'],
    'Urziceni': ['Bucharest', 'Hirsova', 'Vaslui'],
    'Hirsova': ['Urziceni', 'Eforie'],
    'Eforie': ['Hirsova'],
    'Vaslui': ['Urziceni', 'Iasi'],
    'Iasi': ['Vaslui', 'Neamt'],
    'Neamt': ['Iasi']
}

# Heuristic distances to Bucharest
h = {
    'Arad': 366, 'Zerind': 374, 'Oradea': 380,
    'Sibiu': 253, 'Timisoara': 329, 'Lugoj': 244,
    'Mehadia': 241, 'Drobeta': 242, 'Craiova': 160,
    'Rimnicu': 193, 'Fagaras': 176, 'Pitesti': 100,
    'Bucharest': 0, 'Giurgiu': 77, 'Urziceni': 80,
    'Hirsova': 151, 'Eforie': 161, 'Vaslui': 199,
    'Iasi': 226, 'Neamt': 234
}

def greedy_best_first(start, goal):

    # Priority queue stores heuristic and city
    open_list = [(h[start], start)]

    visited = set()
    parent = {}

    while open_list:

        # Select city with smallest heuristic
        _, current = heapq.heappop(open_list)

        if current in visited:
            continue

        visited.add(current)

        # Check goal
        if current == goal:
            path = []

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("Path:", path)
            return

        # Explore neighbours
        for neighbour in graph[current]:

            if neighbour not in visited:
                parent[neighbour] = current

                heapq.heappush(open_list, (h[neighbour], neighbour))

    print("Goal not found!")


# Main program
start = 'Arad'
goal = 'Bucharest' 

greedy_best_first(start, goal)