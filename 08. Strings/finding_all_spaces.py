s = "This is great"
new_s = ""

num_spaces = s.count(" ")
print(num_spaces)

for c in s:
  if c == " ":
    new_s += ""
  else:
    new_s += c
print(new_s)