
# Singly Linked List in Python

# Create a Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create a Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    # Delete a node
    def delete(self, data):
        current = self.head

        if current is None:
            print("List is empty.")
            return

        if current.data == data:
            self.head = current.next
            return

        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return

            current = current.next

        print("Element not found.")

    # Display the linked list
    def display(self):
        current = self.head

        if current is None:
            print("List is empty.")
            return

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Main Program
linked_list = LinkedList()

linked_list.insert(10)
linked_list.insert(20)
linked_list.insert(30)

print("Original Linked List:")
linked_list.display()

linked_list.insert(40)
print("After Insertion:")
linked_list.display()

linked_list.delete(20)
print("After Deletion:")
linked_list.display()
