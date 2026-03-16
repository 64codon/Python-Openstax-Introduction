list1 = [1, 5, 7, 5, 9, 2, 4]
list2 = [1, 3, 10, 5]

total = 0

for i in list1: # Test the code with list2 as well
    # TO DO: add the value of integer i to total if i < 10
  if i >= 10:
    print("An integer greater than or equal to 10 is found in the list.")
    break
  else:
    total += i
else:
  print(f"The total is {total}")