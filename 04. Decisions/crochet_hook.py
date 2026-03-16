# Read in hook and compute diameter in diameter 
size_hook = input("Enter a crochet hook's US size: ")

if size_hook == "B":
  diameter = 2.25
elif size_hook == "C":
  diameter = 2.75
elif size_hook == "D":
  diameter = 3.25
elif size_hook == "E":
  diameter = 3.5
elif size_hook == "F":
  diameter = 3.75
elif size_hook == "G":
  diameter = 4.0
else:
  diameter = -1.0

print(f"{diameter}mm.")