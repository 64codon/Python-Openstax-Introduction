max_row = int(input())
current_row = 1
char = ' '

while current_row <= max_row:
  count = 1
  num_char = max_row - current_row
  print(char * num_char, end = '')
  while count <= current_row:
    print(count, end = ' ')
    count += 1
  current_row += 1
  print()