#Encapsulation
# 1. BankAccount Security
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance   # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: {amount}")
        else:
            print("Insufficient balance or invalid amount")

    def check_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)
print("Balance:", account.check_balance())
print("-" * 40)


# 2. Student Marks
class Student:
    def __init__(self, marks):
        self.__marks = []
        for m in marks:
            if 0 <= m <= 100:   # validation
                self.__marks.append(m)
            else:
                print(f"Invalid mark skipped: {m}")

    def average(self):
        return sum(self.__marks) / len(self.__marks)


s = Student([85, 90, 75, 105])  # 105 is invalid
print("Average Marks:", s.average())
print("-" * 40)












#Abstraction
# 3. Shape Hierarchy
class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area()")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


shapes = [Rectangle(5, 4), Circle(3)]
for shape in shapes:
    print("Area:", shape.area())
print("-" * 40)







# 4. Vehicle Simulation
class Vehicle:
    def start_engine(self):
        raise NotImplementedError

    def stop_engine(self):
        raise NotImplementedError


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started")

    def stop_engine(self):
        print("Car engine stopped")


class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started")

    def stop_engine(self):
        print("Bike engine stopped")


vehicles = [Car(), Bike()]
for v in vehicles:
    v.start_engine()
    v.stop_engine()
print("-" * 40)







#Inheritance
# 5. Library Management
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class EBook(Book):
    def __init__(self, title, author, filesize, fileformat):
        self.title = title
        self.author = author
        self.filesize = filesize
        self.fileformat = fileformat


class PrintedBook(Book):
    def __init__(self, title, author, pages, weight):
        self.title = title
        self.author = author
        self.pages = pages
        self.weight = weight


ebook = EBook("Python Basics", "John", "5MB", "PDF")
pbook = PrintedBook("OOP Concepts", "Alice", 300, "0.5kg")

print(f"EBook: {ebook.title}, {ebook.author}, {ebook.filesize}, {ebook.fileformat}")
print(f"PrintedBook: {pbook.title}, {pbook.author}, {pbook.pages} pages, {pbook.weight}")
print("-" * 40)

#or

# Base Class
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


# Subclass for EBook
class EBook(Book):
    def __init__(self, title, author, filesize, fileformat):
        super().__init__(title, author)   # call parent constructor
        self.filesize = filesize
        self.fileformat = fileformat


# Subclass for PrintedBook
class PrintedBook(Book):
    def __init__(self, title, author, pages, weight):
        super().__init__(title, author)   # call parent constructor
        self.pages = pages
        self.weight = weight


# -------------------------
# Usage
# -------------------------
ebook = EBook("Python Basics", "John", "5MB", "PDF")
pbook = PrintedBook("OOP Concepts", "Alice", 300, "0.5kg")

print(f"EBook: {ebook.title}, {ebook.author}, {ebook.filesize}, {ebook.fileformat}")
print(f"PrintedBook: {pbook.title}, {pbook.author}, {pbook.pages} pages, {pbook.weight}")
print("-" * 40)










#Polymorphism
# 6. Animal Sounds
class Dog:
    def speak(self):
        return "Woof!"


class Cat:
    def speak(self):
        return "Meow!"


class Cow:
    def speak(self):
        return "Moo!"


def make_sound(animal):
    print(animal.speak())


animals = [Dog(), Cat(), Cow()]
for a in animals:
    make_sound(a)
