def prime_number(n):
  is_prime = True

  if n <= 1:
    print(f"The number {n} is not a prime number.")
    return

  for i in range(2, n):
    if n % i == 0:
      is_prime = False
      break
  
  if is_prime:
    print(f"The number {n} is a prime number.")
  else:
    print(f"The number {n} is not a prime number.")

num = int(input("Enter an integer: "))
prime_number(num)