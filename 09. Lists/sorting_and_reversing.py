num_list = [3, 32, -23, 699, 75, -101, 22, 45, 94, -3, 2]

# Methods like .sort(), .append(), .pop(), etc. act on the original list. They modify the list stored in the same memory address.
num_list.sort()
print(num_list)

print()

num_list.reverse()
print(num_list)