# Stack Implementation using Python List

stack = []

# Push elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# Pop element
removed = stack.pop()
print("Removed element:", removed)

# Peek element
print("Top element:", stack[-1])

print("Final Stack:", stack)