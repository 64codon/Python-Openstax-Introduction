# Get n1 and n2
n1 = int(input("Enter the first integer: "))
n2 = int(input("Enter a second integer that is greater than the first: "))

# Ensure that n2 > n1
if not n2 > n1:
  print("Error: The second integer must be greater than the first!")
  quit()

# Print even numbers in increasing order (inclusive)
if (n1 % 2 == 0):
  for i in range(n1, (n2 + 1), 2):
    print(i, end = ' ')
else:
  for i in range((n1 + 1), (n2 + 1), 2):
    print(i, end = ' ')

print()

# Print odd numbers in decreasing order (exclusive)
if (n2 % 2 != 0):
  for i in range((n2 - 2), n1, -2):
    print(i, end = ' ')
else:
  for i in range((n2 - 1), n1, -2):
    print(i, end = ' ')
