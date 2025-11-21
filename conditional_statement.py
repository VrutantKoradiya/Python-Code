# 1. Check Even or Odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")


# 2. Check Voting Eligibility
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote ✅")
else:
    print("You are NOT eligible to vote ❌")




# 3. Find Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a, "is larger")
elif b > a:
    print(b, "is larger")
else:
    print("Both numbers are equal")




# 4. Find Largest of Three Numbers
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))
if x >= y and x >= z:
    print(x, "is the largest")
elif y >= x and y >= z:
    print(y, "is the largest")
else:
    print(z, "is the largest")




# 5. Check Leap Year
year = int(input("Enter a year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year ✅")
else:
    print(year, "is NOT a Leap Year ❌")



# 1. Check Character Type (Alphabet, Digit, Special Character)
ch = input("Enter any character: ")

if ch.isalpha():
    print(ch, "is an Alphabet")
elif ch.isdigit():
    print(ch, "is a Digit")
else:
    print(ch, "is a Special Character")




# 2. ATM Withdrawal System
balance = 5000  # Initial balance
amount = int(input("\nEnter withdrawal amount: "))

if amount <= 0:
    print("Invalid amount ❌")
elif amount > balance:
    print("Insufficient balance ❌")
else:
    balance -= amount
    print("Withdrawal successful ✅")
    print("Remaining Balance:", balance)




# 3. Simple Calculator
print("\n--- Simple Calculator ---")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == '+':
    print("Result =", a + b)
elif op == '-':
    print("Result =", a - b)
elif op == '*':
    print("Result =", a * b)
elif op == '/':
    if b != 0:
        print("Result =", a / b)
    else:
        print("Error: Division by Zero ❌")
else:
    print("Invalid Operator ❌")




# 4. Triangle Validity
print("\n--- Triangle Validity ---")
side1 = int(input("Enter first side: "))
side2 = int(input("Enter second side: "))
side3 = int(input("Enter third side: "))

# Triangle Rule: sum of any two sides > third side
if (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
    print("Valid Triangle ✅")
else:
    print("Not a Valid Triangle ❌")
