# Customer Service Queue System

from collections import deque

customers = deque()

while True:
    print("\n--- Customer Service System ---")
    print("1. Add Customer")
    print("2. Serve Customer")
    print("3. View Waiting Customers")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter customer name: ")
        customers.append(name)
        print(name, "added to the queue.")

    elif choice == "2":
        if customers:
            served = customers.popleft()
            print("Serving customer:", served)
        else:
            print("No customers waiting.")

    elif choice == "3":
        if customers:
            print("Waiting customers:", list(customers))
        else:
            print("Queue is empty.")

    elif choice == "4":
        print("Exiting Customer Service System.")
        break

    else:
        print("Invalid choice. Try again.")