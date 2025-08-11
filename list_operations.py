# Initialize an empty list
my_list = []

# Append elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("Initial list:", my_list)

# Insert an element at a specific index
my_list.insert(1, 15) 
print("After inserting 15 at second position:", my_list)

# Extend my_list with another list
my_list.extend([50, 60, 70])
print("After extending with [50, 60, 70]:", my_list)

# Remove last element
del my_list[-1]
print("After removing last element:", my_list)

# Sort list in ascending order
my_list.sort()
print("After sorting:", my_list)

# Find and print specific index of a value
print(f"The index of 30 is: {my_list.index(30)}")