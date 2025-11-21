# 1. Sum of numbers → Write a program to calculate the sum of numbers from 1 to n.

n = int(input("Enter n for sum (for loop): "))
sum_for = 0

for i in range(1, n+1):
    sum_for += i

print("Sum :", sum_for)




print("using while loop")
n = int(input("Enter n for sum (while loop): "))
sum_while = 0
i = 1

while i <= n:
    sum_while += i
    i += 1

print("Sum :", sum_while)











# 2. Count digits → Input a number and count how many digits it has.


num = input("Enter a number to count digits (for loop): ")
count_for = 0

for _ in num:
    count_for += 1
print("Number of digits (for loop):", count_for)

print("by while")

num = int(input("Enter a number to count digits (while loop): "))
count_while = 0

while num > 0:
    num //= 10
    count_while += 1

print("Number of digits (while loop):", count_while)









# 3. Reverse a number → Input a number and print its reverse.

# Using for loop (string method)
num = input("Enter a number to reverse (for loop): ")
rev_for = ""
for digit in num:
    rev_for = digit + rev_for
print("Reversed number (for loop):", rev_for)












# 4. Multiplication table → Print the multiplication table of any number using a loop.

# Using for loop
num = int(input("Enter a number for multiplication table (for loop): "))
for i in range(1, 11):
    print(num, "x", i, "=", num*i)


print("by while")
num = int(input("Enter a number for multiplication table (while loop): "))
i = 1
while i <= 10:
    print(num, "x", i, "=", num*i)
    i += 1









# 5. Factorial of a number → Using loop, find factorial.

# Using for loop
n = int(input("Enter a number for factorial (for loop): "))
fact_for = 1
for i in range(1, n+1):
    fact_for *= i
print("Factorial using for loop:", fact_for)




print("by while")
n = int(input("Enter a number for factorial (while loop): "))
fact_while = 1
i = 1
while i <= n:
    fact_while *= i
    i += 1
print("Factorial using while loop:", fact_while)







# 6. Fibonacci series → Print first n Fibonacci numbers.

# Using for loop
n = int(input("Enter how many Fibonacci numbers (for loop): "))
a, b = 0, 1
print(f"{a} {b}",end=" ")

for _ in range(n):
    c = a + b
    print(c, end=" ")
    a, b = b,c
print()


#armstrong number
num = int(input("Enter a number: "))


digits = str(num)
power = len(digits)


sum_of_powers = sum(int(digit) ** power for digit in digits)


if num == sum_of_powers:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")






# 1. Check prime number → Input a number and check if it is prime or not.
num = int(input("Enter a number to check prime: "))
is_prime = True
if num < 2:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(num, "is a Prime number")
else:
    print(num, "is NOT a Prime number")


# 2. Right Triangle Star Pattern
# Example for n=5:
# *
# **
# ***
# ****
# *****
n = int(input("Enter rows for Right Triangle pattern: "))
for i in range(1, n+1):
    print("*" * i)




# 3. Pyramid Star Pattern
# Example for n=5:
#     *    
#    ***   
#   *****  
#  ******* 
# *********
n = int(input("Enter rows for Pyramid pattern: "))
for i in range(1, n+1):
    print(" " * (n-i) + "*" * (2*i-1))




# 4. Number Triangle Pattern
# Example for n=5:
# 1
# 12
# 123
# 1234
# 12345
n = int(input("Enter rows for Number Triangle pattern: "))
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end="")
    print()



