def factorial(n):
  # Edge Case
  if n < 0:
    print("Invalid input: n is less than 1,")
    return

  evaluate_factorial = 1
  for i in range(1, (n + 1)):
    evaluate_factorial *= i
  print(f"The factorial of {n} is: {evaluate_factorial}")

num = int(input("Enter a number: "))
factorial(num)