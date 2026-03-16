i = 9 # Initialization

while i > 0: # Loop condition
  j = 1 # Initialization
  while j <= i: # Essential loop condition for determing the length of the row
    print(j, end = ' ') # Print function
    j += 1 # Expanding the row
  i -= 1 # Decreasing the length of the next row
  print() # Begin a new row