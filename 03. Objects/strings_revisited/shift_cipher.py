# Fetch Inputs
word = input("Enter a 3-letter word: ")
value_shift = int(input("Shift by how many letters? "))

# Evaluate the shift
cipher1 = ord(word[0]) + value_shift
cipher2 = ord(word[1]) + value_shift
cipher3 = ord(word[2]) + value_shift

ciphered_word = chr(cipher1)+chr(cipher2)+chr(cipher3)

# Print the Ciphered Word
print(ciphered_word)