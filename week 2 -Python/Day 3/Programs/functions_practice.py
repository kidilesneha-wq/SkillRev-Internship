# 1. Normal Function
def greet(name):
    print("Hello", name)


# 2. Function with Return Value
def add(a, b):
    return a + b


# 3. Default Argument
def welcome(name="Student"):
    print("Welcome", name)


# 4. *args
def total_marks(*marks):
    print("Total Marks:", sum(marks))


# 5. **kwargs
def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)


# 6. Nested Function
def outer_function():
    print("This is outer function")

    def inner_function():
        print("This is inner function")

    inner_function()


# 7. Lambda Function
square = lambda number: number * number


# Function Calls
print("--- Python Functions Practice ---")

greet("Sneha")

print("Addition:", add(10, 20))

welcome()
welcome("Sneha")

total_marks(80, 85, 90)

student_details(name="Sneha", course="Python", marks=90)

outer_function()

print("Square:", square(5))