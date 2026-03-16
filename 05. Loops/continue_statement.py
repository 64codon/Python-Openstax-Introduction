my_list = [1, 5, 7, 12, 5, 17, 9, 2, 4]

total = 0

for i in my_list: # Iterate over i
  if i < 5:
    continue

  else: 
    total += i # iterate over total and add i to it each time

print(total)