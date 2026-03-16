def fib(n):
  if n == 0 or n == 1:
    return n
  elif n > 1:
    return fib(n-1) + fib (n-2)
  else:
    print("Fibonacci numbers begin at 0.")
    return

n = int(input("Generate a Fibonacci sequence up to the nth number:\n"))
print(fib(n))