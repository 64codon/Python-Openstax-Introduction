string_variable = "testet"
indices = [0, 1, 3]

new_string = ""

for i in range(len(string_variable)):
  if i not in indices:
    new_string += string_variable[i]

print(new_string)