def power(x, y):
  if y == 1:
    return x
  elif y > 1:
    return x * power(x, y - 1)
  else:
    print("Error: Negative or Fractional Power.")


int1 = int(input("First Integer:\n"))
int2 = int(input("Second Integer:\n"))
print(power(int1, int2))