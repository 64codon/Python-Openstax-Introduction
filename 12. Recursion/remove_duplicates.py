def rem_dup(num_list):
  if (num_list is None) or (len(num_list) <= 1): # Base Case
    return num_list
  
  current_target = num_list[0]
  sliced_list = num_list[1:]
  
  if current_target in sliced_list:
    return rem_dup(sliced_list)
  else:
    return [current_target] + rem_dup(sliced_list)
  
test_list = [5, 5, 2, 1, 3, 1, 6]
print(rem_dup(test_list))