num_row = 5
current_row = 1

while current_row <= num_row:
  count = current_row
  while count >= 1:
    print(count, end = " ")
    count -= 1
  current_row += 1
  print()