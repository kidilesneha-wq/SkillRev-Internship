# 1. Inheritance
class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

    def display(self):
        print("Student Name:", self.name)
        print("Course:", self.course)


# 2. Encapsulation
class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print("Bank Balance:", self.__balance)


# 3. Polymorphism
class Dog:
    def sound(self):
        print("Dog makes: Bark")


class Cat:
    def sound(self):
        print("Cat makes: Meow")


# Create objects
print("--- INHERITANCE ---")
student = Student("Sneha", "Python")
student.display()

print("\n--- ENCAPSULATION ---")
bank = Bank(5000)
bank.show_balance()

print("\n--- POLYMORPHISM ---")
dog = Dog()
cat = Cat()

dog.sound()
cat.sound()