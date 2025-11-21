# 1. Sum Function
def sum_two(a, b):
    return a + b

# 2. Even or Odd
def check_even_odd(num):
    return "Even" if num % 2 == 0 else "Odd"

# 3. Factorial
def fac(n):
    fact_for = 1
    for i in range(1, n+1):
        fact_for *= i
    print("Factorial using for loop:", fact_for)
    
fac(5) 



# 4. Greatest of Three
def greatest_of_three(a, b, c):
    return max(a, b, c)



# 5. Palindrome Check
def is_palindrome(s):
    return s == s[::-1]

# 6. Fibonacci Series
# Function to print Fibonacci series up to n terms
def fibonacci(n):
    a, b = 0, 1   # first two numbers
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b   # update values




# --- Usage ---
terms = int(input("Enter number of terms: "))
print("Fibonacci Series:")
fibonacci(terms)


# 7. Count Vowels
# Function to count vowels in a string
def count_vowels(text):
    vowels = "aeiouAEIOU"   # Both lowercase and uppercase vowels
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


# --- Usage ---
word = input("Enter any text: ")
print("Number of vowels:", count_vowels(word))

    

# 8. Prime Check
def is_prime(num):
    if num <= 1:
        return False
    else:
        for i in range(2, num):
            if num % i == 0:
                return False
            else:
                return True
    
        

# 9. Armstrong Number
def is_armstrong(num):
    power = len(str(num))
    return num == sum(int(digit) ** power for digit in str(num))











#lambda function
# A lambda function is a small anonymous function (function without a name).
#It can take any number of arguments, but can only contain one expression.


# Syntax: lambda arguments: expression


# lambda → keyword
# arguments → inputs to function (like parameters)
# expression → single line operation (automatically returned, no need for return)


# 1. Lambda to add 2 numbers
add = lambda a, b: a + b
print("Addition:", add(5, 3))


# 2. Lambda to check even or odd
check_even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print("7 is", check_even_odd(7))
print("10 is", check_even_odd(10))


# 3. Lambda to find square and cube of a number
square = lambda x: x ** 2
cube = lambda x: x ** 3
print("Square of 4:", square(4))
print("Cube of 3:", cube(3))


# 4. Lambda to reverse a string
reverse_str = lambda s: s[::-1]
print("Reverse of 'Python':", reverse_str("Python"))


# 5. Lambda to find maximum of two numbers
maximum = lambda a, b: a if a > b else b
print("Maximum of 12 and 25:", maximum(12, 25))

