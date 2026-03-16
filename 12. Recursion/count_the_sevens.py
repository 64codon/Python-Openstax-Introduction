def count_sevens(n):
  if n < 10:
    if n == 7:
      return 1
    else:
      return 0
  elif n % 10 == 7:
    return 1 + count_sevens(n // 10)
  else:
    return 0 + count_sevens(n // 10)
  
print(count_sevens(23232))