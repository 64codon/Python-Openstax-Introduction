number = int(input())

for i in range(2, number):
  if number % i != 0:
    continue
  else:
    print(f"{number} is not a prime number")
    break
else:
  print(f"{number} is a prime number")

