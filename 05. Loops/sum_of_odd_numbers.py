n1 = int(input("Enter an integer: "))
n2 = int(input("Enter another integer: "))

index = n1
total = 0
while index <= n2:
  if index % 2 != 0:
    total = total + index
  index += 1

print(total)