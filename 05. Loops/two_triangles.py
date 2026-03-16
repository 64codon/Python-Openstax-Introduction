char = ' '
max_length = int(input())

for c in range (2):
  if c == 0:
    char = "*"
  else:
    char = "+"
  
  row_length = max_length
  
  while row_length > 0:
    print(char * row_length)
    row_length -= 1