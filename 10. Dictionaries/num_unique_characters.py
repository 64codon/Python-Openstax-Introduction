string_value = "This is a string"

# Create a dictionary and count the number of unique characters in string_value
unique_char = dict()
count = 1

for c in string_value:
  if c in unique_char.keys():
    continue
  else:
    unique_char[c] = count
    count += 1

print(len(list(unique_char.values())))