usr_in = input()

# TODO: counting the number of space characters in usr_in
count = 0 # Initialization
for c in usr_in:
  if c == " ":
    count += 1

print(f"The number of space characters: {count}")