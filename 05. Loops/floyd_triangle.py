num_row = int(input())
print()

# Variable Initialization
current_row = 1 # The row pointer
count = 1 # The value to print

while current_row <= num_row:
  # Count the variables in each row
  elements_listed = 0 # Variable Initialization for each time the inner loop is iterated
  while elements_listed < current_row:
    print(count, end = " ")
    count += 1 # Stepsize
    elements_listed += 1 # Stepsize
  current_row += 1 # Stepsize
  print()