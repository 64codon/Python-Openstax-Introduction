def cell_multiplication(hr):
  if hr == 0:
    return 1
  else:
    return 2 * cell_multiplication(hr-1)
  
print(cell_multiplication(4))