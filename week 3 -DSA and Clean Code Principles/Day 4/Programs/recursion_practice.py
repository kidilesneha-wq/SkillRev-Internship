
# 1. Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# 2. Fibonacci using recursion
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Sum of natural numbers
def natural_sum(n):
    if n == 0:
        return 0
    return n + natural_sum(n - 1)


# 4. Reverse a string using recursion
def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


print("Factorial of 5:", factorial(5))

print("Fibonacci sequence:")
for i in range(7):
    print(fibonacci(i), end=" ")

print("\nSum of first 10 natural numbers:", natural_sum(10))

print("Reverse of Python:", reverse_string("Python"))
