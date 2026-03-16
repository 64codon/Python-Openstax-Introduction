def permutation_check(list1, list2):
  if (list1 is None and list2 is None) or (len(list1) == 0 and len(list2) == 0):
    return True
  elif len(list1) != len(list2):
    return False
  else:
    if list1.count(list1[0]) == list2.count(list1[0]):
      target_freeze = list1[0]
      list1.remove(target_freeze)
      list2.remove(target_freeze)
      return permutation_check(list1, list2)
    else: 
      return False


num_list1 = [1, 3, 9, 7, 3]
num_list2 = [9, 7, 3, 1, 3]

check1 = permutation_check(num_list1.copy(), num_list2.copy())
print(check1)