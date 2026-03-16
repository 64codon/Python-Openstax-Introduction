n = int(input("The base of the triangle: "))

while n != 0:
  for i in range(1, (n + 1)):
    print(i, end = " ")
  print()
  n -= 1