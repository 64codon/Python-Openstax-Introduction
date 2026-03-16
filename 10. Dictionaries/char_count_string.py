string_value = "This is a string"

# Create a dictionary and count the number of occurrences of characters
dict_char = dict()

for c in string_value:
  dict_char[c] = (dict_char.get(c, 0) + 1)

print(dict_char)