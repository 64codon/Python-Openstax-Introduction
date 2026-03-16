def binary_search(search_list, low, high, key):
    if high >= low:
      mid = (high + low) // 2

      if search_list[mid] == key:
          return mid
      
      elif key > search_list[mid]:
          return binary_search(search_list, mid + 1, high, key)
      
      else:
          return binary_search(search_list, low, mid - 1, key)
      
    else:
        return "Not Found."
    
    
# Test list
in_list = [1, 3, 13, 16, 19, 22, 27, 32, 48, 66, 78, 99, 111, 122]

# Call binary search function
print(binary_search(in_list, 0, len(in_list)-1, 48)) # Key exists at index 8

print(binary_search(in_list, 0, len(in_list)-1, 86)) # Key does not exist
