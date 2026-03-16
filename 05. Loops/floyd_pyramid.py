def floyd_triangle(num_rows):
  count = 1
  for current_row in range(1, num_rows+1):
    print(f" {(num_rows - current_row) * ' ' }", end='')
    for i in range(1, current_row + 1):
      print(count, end=' ')
      count += 1
    print()

floyd_triangle(4)