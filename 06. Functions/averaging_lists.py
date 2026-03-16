# Define avg_list()
def avg_list(current_list):
  num = len(current_list)
  sum = 0 # Initialization
  for element in current_list:
    sum += element
  return (sum / num)

list1 = [34, 29, 77, 30, 48, 92]
print(list1)
print(f"Avg is: {avg_list(list1):.1f}")
list2 = [4, 2, 12, 8, 8]
print(list2)
print(f"Avg is: {avg_list(list2):.1f}")