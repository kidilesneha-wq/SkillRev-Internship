# Array Example using Python List

numbers = [10, 20, 30, 40, 50]

print("Array elements:", numbers)
print("First element:", numbers[0])
print("Last element:", numbers[-1])
# Stack Example (LIFO - Last In, First Out)

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("\nStack elements:", stack)

removed = stack.pop()

print("Removed element:", removed)
print("Stack after pop:", stack)

# Queue Example (FIFO - First In, First Out)

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print("\nQueue elements:", list(queue))

removed = queue.popleft()

print("Removed element:", removed)
print("Queue after removal:", list(queue))

# Linked List Example

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

current = first

print("\nLinked List elements:")

while current:
    print(current.data)
    current = current.next