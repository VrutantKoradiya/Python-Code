#operation
# Given a = {1,2,3,4} and b = {3,4,5,6},
# Find the union, intersection, difference, and symmetric difference.
a = {1,2,3,4}
b = {3,4,5,6}
print(f"diff is :{a - b}")
print(f"union is :{a | b}")
print(f"intersection is :{a & b}")
print(f"symmetric diff is :{a ^ b}")

print("*" * 10)


# Check if {1,2} is a subset of {1,2,3,4}.
c={1,2}
d={1,2,3,4}
print(f"is c is subset of d : {c.issubset(d)}")
print("*" * 10)



# Remove duplicates from [1,2,2,3,4,4,5] using a set.
list = [1,2,2,3,4,4,5]
set = set(list)
print(set)

print("*" * 10)





#methods
# Start with s = {10,20,30}.
# Add 40 using add().
# Add [50,60] using update().
s = {10,20,30}
s.add(40)
s.update([50,60])
print(s)

print("*" * 10)




# Start with s = {1,2,3}.
# Remove 2 using remove().
# Try removing 5 using discard().
# Pop one element and print the updated set.
s3 = {1,2,3}
s3.remove(2)
s3.discard(5)
s3.pop()
print(s3)

print("*" * 10)






# Given s1 = {10,20,30,40} and s2 = {30,40},
# Check if s2 is a subset of s1.
# Check if s1 is a superset of s2.

s1 = {10,20,30,40} 
s2 = {30,40}

print(f"s2 is a subset of s1 ? {s2} {s1}: {s2.issubset(s1)}")
print(f"s1 is a superset of s2 ? {s1} {s2}: {s1.issubset(s2)}")


print("END "+ "---" *20 + " END" )










