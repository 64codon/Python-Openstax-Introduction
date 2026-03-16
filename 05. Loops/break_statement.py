usr = input()

# Printing the given input
print("You have entered", usr)
print()

# Initialization of found
found = False

# Iterating over the string to check whether it contains a space character
for c in usr:
  if c == " ":
    print("Found")
    found = True # Flipping the switch on found to cancel the next if statement
    break

if not found: # If found was never True, then the string contains no space character
  print("Not found")