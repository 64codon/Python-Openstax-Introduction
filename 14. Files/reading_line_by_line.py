fileobj = open("input.txt")

# Retrieve the line containing the number of elements in the list
# Slice the string and explicitly convert it into an integer
num = fileobj.readline().split(": ")
num = int(num[-1])
elements_sum = 0

# Get the sum of elements within the list
for i in range(num):
  curr = int(fileobj.readline())
  elements_sum += curr

# Evaluate the average using the sum of elements and number of elements
avg = elements_sum / num
print(avg)

# Close the file
fileobj.close()