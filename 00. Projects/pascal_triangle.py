def rec_factorial(n):
  if n == 0 or n == 1:
    return 1
  else:
    return n * rec_factorial(n-1)

def pascal_triangle(n):
  for num_power in range(n):
    print(f"{(n - (num_power + 1)) * '   ' }", end='')
    for i_element in range(num_power + 1):
      numerator = rec_factorial(num_power)
      denominator = rec_factorial(i_element) * rec_factorial(num_power - i_element)
      binomial_c = numerator // denominator

      print(f"{binomial_c:^6}", end='')
    print()

n = int(input("Enter the number of rows: \n"))
pascal_triangle(n)