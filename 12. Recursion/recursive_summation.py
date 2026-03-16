def rec_sum(n):
  if n < 0:
    print("Error: n must be a positive integer")
    return -1
  elif n == 0: # Base Case
    return n
  else:
    return n + rec_sum(n-1) # Recursive Case
  
# Take the input from the user
num = int(input("n = "))

# Call the recursive function
print(rec_sum(num))