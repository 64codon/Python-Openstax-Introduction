cells_num = int(input("Enter the number of cells in the petri dish: "))
cells_cap = int(input("The maximum number of cells to grow: "))

# Initialization
hour = 0

# While loop
while (cells_num * 2) <= cells_cap:
  hour += 1
  cells_num *= 2
  print(f"Number: {cells_num} cells")
  print(f"Duration: {hour}h.")
  print()

print(f"Culture full at hour {hour} with {cells_num} cells.")