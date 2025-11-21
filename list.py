#  ✅ Operations 

# Given lst = [1,2,3,4,5,6,7],
# Print the first 3 elements, the last 2 elements, and the middle slice (3 to 5).
lst = [1,2,3,4,5,6,7]
print(f"first 3 elements {lst[:3]}")
print(f"last 2 element {lst[-2:]}")
print(f"middle  slice (3 to 5) {lst[2:5]}")

print("-" * 10)




# Concatenate [1,2,3] and [4,5,6], then repeat the result twice.
list1 = [1,2,3]
list2 = [4,5,6]
con = list1 + list2
print(con)
print(con * 2)
print("-" * 10)




# Check if "mango" is present in ["apple", "banana", "mango", "cherry"].
list3 = ["apple", "banana", "mango", "cherry"]
print("mango" in list3)

print("-" * 10)






# ✅ Methods

# Start with lst = [10, 20, 30].
# Add 40 using append(),
# Insert 15 at index 1,
# Extend with [50, 60].
list4 = [10, 20, 30]
list4.append(40)
list4.insert(1,15)
list4.extend([50,60])

print(list4)

print("-" * 10)






# Given lst = [5,3,8,6,7,2],
# Sort it in ascending order, then reverse it.
list5 = [5,3,8,6,7,2]
list5.sort()
list5.reverse()

print(list5)

print("-" * 10)




# Given lst = [1,2,2,3,4,2,5],
# Find how many times 2 occurs, and remove the first 2.
list6 = [1,2,2,3,4,2,5]
print(list6.count(2))
list6.remove(2) #so in short when i remove 2 then it will remove first 2 not all right ?
print(list6)

print("End" + "-" * 10+" End") 









