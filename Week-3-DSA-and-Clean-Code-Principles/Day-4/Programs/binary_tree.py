
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Creating a binary tree
root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)


# Display tree using preorder traversal
def preorder(node):
    if node is None:
        return

    print(node.data, end=" ")
    preorder(node.left)
    preorder(node.right)


print("Preorder Traversal:")
preorder(root)
