s_input = input("Enter a letter: ")
print("Is the character between the letter A and T?")

if 'a' <= s_input.lower() <= 't':
  print(True)
else:
  print(False)