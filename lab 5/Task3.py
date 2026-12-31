import heapq

# Create an empty priority queue
priority_queue = []

# Insert elements with priority
heapq.heappush(priority_queue, (3, "Ali"))
heapq.heappush(priority_queue, (1, "Ahmed"))
heapq.heappush(priority_queue, (4, "Sara"))
heapq.heappush(priority_queue, (2, "Anfal"))

print("Priority Queue:")

# Remove elements according to priority
while priority_queue:

    priority, name = heapq.heappop(priority_queue)

    print(name, "Priority:", priority)