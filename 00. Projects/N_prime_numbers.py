N = int(input())
print()

count = 2

while N > 0:
  is_prime = True
  for i in range(2, count): 
    if count % i != 0: 
      continue 
    else: 
      is_prime = False 
      break
  if is_prime == True:
    print(count)
    N -= 1
  count += 1