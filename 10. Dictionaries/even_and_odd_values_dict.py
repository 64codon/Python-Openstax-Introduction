input_list = [1, 2, 3, 4, 5, 6, 7]

# Create a dictionary my_dict with two keys
my_dict = {"even": [], "odd": []}

for i in input_list:
  if i % 2 == 0:
    my_dict["even"].append(i)
  else:
    my_dict["odd"].append(i)

# Print the content of the dictionary after the population
print(my_dict)