# Operations
# Create a dictionary student = {"name": "John", "age": 20, "course": "Python"} and:
# Change the age to 21.
# Add "marks": 95.
# Delete "course".
student = {"name": "John", "age": 20, "course": "Python"} 
student["age"] = 21
student.update({"marks":95})
student.pop("course")
print(student)

print("##" * 35)


# Given d = {"a":1, "b":2, "c":3}:
# Check if "b" exists.
# Print all keys using a loop.
d = {"a":1, "x":2, "c":3}
print("yes") if "b" in d else print("No")

for i in d:
    print(i ,end=" ")

print()
print("##" * 35)




# Create a dictionary of squares {1:1, 2:4, 3:9, 4:16, 5:25} using a loop.
d1 = {}

for i in range(1,6):
    d1[i] = i * i
    
print(d1)

print("##" * 35)





# ✅ Methods
# Given d = {"x":10, "y":20, "z":30}:
# Print all keys using keys().
# Print all values using values().
# Print all key-value pairs using items().
d3 = {"x":10, "y":20, "z":30}
print(f"keys are  :{d3.keys()}")
print(f"values are : {d3.values()}")
print(f"key vaue pair is {d3.items()}")

print("##" * 35)




# Given student = {"name":"Amit", "age":25, "course":"Python"}:
# Safely get "marks" using get().
# Remove "age" using pop().
# Add "marks": 88 using update().

s1 = {"name":"Amit", "age":25, "course":"Python"}
print(s1.get("marks"))
s1.pop("age")
s1.update({"marks":88})
print(s1)
print("##" * 35)



# Given d = {"a":100, "b":200, "c":300}:
# Remove last inserted item using popitem().
# Make a copy of dictionary.
# Clear the dictionary.

d5= {"a":100, "b":200, "c":300}
d5.popitem()
d6 = d5.copy()
print(d6)
d5.clear()
print(d5)
print("##" * 35)






# Operations
# Create a dictionary student = {"name": "John", "age": 20, "course": "Python"} and:
# Change the age to 21.
# Add "marks": 95.
# Delete "course".
student = {"name": "John", "age": 20, "course": "Python"} 
student["age"] = 21
student.update({"marks":95})
student.pop("course")
print(student)

print("##" * 35)


# Given d = {"a":1, "b":2, "c":3}:
# Check if "b" exists.
# Print all keys using a loop.
d = {"a":1, "x":2, "c":3}
print("yes") if "b" in d else print("No")

for i in d:
    print(i ,end=" ")

print()
print("##" * 35)




# Create a dictionary of squares {1:1, 2:4, 3:9, 4:16, 5:25} using a loop.
d1 = {}

for i in range(1,6):
    d1[i] = i * i
    
print(d1)

print("##" * 35)





# ✅ Methods
# Given d = {"x":10, "y":20, "z":30}:
# Print all keys using keys().
# Print all values using values().
# Print all key-value pairs using items().
d3 = {"x":10, "y":20, "z":30}
print(f"keys are  :{d3.keys()}")
print(f"values are : {d3.values()}")
print(f"key vaue pair is {d3.items()}")

print("##" * 35)




# Given student = {"name":"Amit", "age":25, "course":"Python"}:
# Safely get "marks" using get().
# Remove "age" using pop().
# Add "marks": 88 using update().

s1 = {"name":"Amit", "age":25, "course":"Python"}
print(s1.get("marks"))
s1.pop("age")
s1.update({"marks":88})
print(s1)
print("##" * 35)



# Given d = {"a":100, "b":200, "c":300}:
# Remove last inserted item using popitem().
# Make a copy of dictionary.
# Clear the dictionary.

d5= {"a":100, "b":200, "c":300}
d5.popitem()
d6 = d5.copy()
print(d6)
d5.clear()
print(d5)
print("##" * 35)






