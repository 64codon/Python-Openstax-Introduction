def rec_digit_sum(n):
  if n < 10:
    return n
  else:
    return n % 10 + rec_digit_sum(n // 10)

print(rec_digit_sum(6721))