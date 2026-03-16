def is_symmetric(sequence):
  # First Base Case
  if sequence == "":
    return True
  # Recursion Case
  elif sequence[0] == sequence[-1]:
    # Note that the end of the range is exclusive; -1 refers to position -2 in the string
    return is_symmetric(sequence[1:-1]) 
  # Second Base Case
  else:
    return False
  
dna_sequence = input("Enter the DNA sequence:\n")
print(is_symmetric(dna_sequence))