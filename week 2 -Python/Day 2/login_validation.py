
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login successful!")
elif username == "" or password == "":
    print("Username and password cannot be empty.")
else:
    print("Invalid username or password.")
