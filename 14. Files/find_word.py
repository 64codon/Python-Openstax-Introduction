word = (input("Enter a word: "))

# Step 1: Prompt for a filename until the file is found.

while True:
  try:
    filename = input("Enter the file's name/path: \n")
    fileobj = open(filename)
    break
  except FileNotFoundError:
    print("File not found: Please re-enter the file's name/path.")

# Step 2: Look for the word on each line of the file.
for line in fileobj:
  if word.lower() in line.lower(): 
    print(line.strip("\n"))

fileobj.close()