def rec_pow(x, y):
  if y == 0:
    return 1
  elif y > 0:
    return x * rec_pow(x, y - 1)
  else:
    return 1/x * rec_pow(x, y + 1)
  
base = int(input("Enter the base: \n"))
power = int(input("Enter the power: \n"))

print(rec_pow(base, power))