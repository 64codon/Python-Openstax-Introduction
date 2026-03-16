# Get the starting and ending hours
h1 = int(input("The starting hour: "))
h2 = int(input("The ending hour: "))

starting_hour = h1 # The variable which will be used in the while loop
total_energy = 0 # The sum of the series

# While statement
while (starting_hour <= h2): # Notice that we kept h1 clean and did the dirty work with starting_hour
  if (starting_hour % 3 == 0): # If statement for evaluating total_energy
    total_energy += starting_hour
  starting_hour += 1 # The loop condition; that's why we used starting_hour, because h1 should be a constant.

print()
print(total_energy)