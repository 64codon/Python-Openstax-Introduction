n1 = int(input("Enter an integer: "))
n2 = int(input("Enter another integer larger than the first one: "))

# Ensuring that n2 is greater than n1
if not n1 < n2:
  print("Error: the second integer must be greater than the first integer!")
  quit()

# TODO: printing even numbers in increasing order (inclusive)
for i in range(n1, (n2 + 1), 1):
  if (i % 2 == 0):
    print(i, end = ' ')

print()

# TODO: printing odd numbers in decreasing order (exclusive)
for i in range((n2 - 1), n1, -1):
  if (i % 2 != 0):
    print(i, end = ' ')