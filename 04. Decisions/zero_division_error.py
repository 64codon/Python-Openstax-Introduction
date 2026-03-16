# Get the numerator and the denominator
num = int(input("Numerator: "))
den = int(input("Denominator: "))

# If condition to prevent an input of zero in the denominator
if den == 0: ## The Obstacle
  den = int(input("Invalid denominator - Enter a non-zero integer: "))

# The code carries on from here!
result = num / den
print(result)