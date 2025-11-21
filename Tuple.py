# ✅ Operations

# Create a tuple (1,2,3,4,5,6,7,8,9,10) and:
# Slice elements from index 2 to 6.
# Print only even numbers using slicing/step.
a = (1,2,4,3,5,6,7,8,9,10) 
print(f"slicing is : {a[2:6]}")

evenNUm = tuple(i for i in a if i % 2 == 0)
print(f"even number from {a} is : {evenNUm}")

print("##" * 35)


# Concatenate (1,2,3) and (4,5,6) then repeat it twice.
b = (1,2,3)
c= (4,5,6)
print(f"final is  : {b + c}" )

print("##" * 35)



# Check if 7 exists in (3,6,9,12,15) and print "Yes" or "No".
d = (3,6,9,12,15)
if 7 in d:
    print("True")
else:
    print("FAlse")
print("##" * 35)







# ✅ Methods

# Given t = (1,2,2,3,4,2,5):
# Find how many times 2 occurs.
# Find the first index of 2.
t = (1,2,2,3,4,2,5)
print(f"2 coours {t.count(2)} times")
print(f"first index of 2 is : {t.index(2)}")

print("##" * 35)




# Given t = ("a","b","c","a","d","a"):
# Count how many "a" are present.
# Get the index of first "c".
t1  = ("a","b","c","a","d","a")
print(f" how many 'a' are present is : {t1.count("a")}")





# Given t = (10,20,30,40,50):
# Try finding index of 30.
# What happens if you search index of 100?
t3 = (10,20,30,40,50)
print(f"index of 30 is : {t3.index(30)}")
#print(f"index od 100 is : {t3.index(100)}") # ans : tuple.index(x): x not in tuple
print("##" * 35)