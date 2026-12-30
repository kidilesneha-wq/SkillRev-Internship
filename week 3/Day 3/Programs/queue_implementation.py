# Queue Implementation using collections.deque

from collections import deque

queue = deque()

# Enqueue elements
queue.append("Customer 1")
queue.append("Customer 2")
queue.append("Customer 3")

print("Queue:", queue)

# Dequeue element
removed = queue.popleft()
print("Removed element:", removed)

# Front element
print("Front element:", queue[0])

print("Final Queue:", queue)
