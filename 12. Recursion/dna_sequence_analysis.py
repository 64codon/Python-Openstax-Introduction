def count_adenine(dna):
  if dna == "":
    return 0
  elif dna[0] == "A":
    return 1 + count_adenine(dna[1:])
  else:
    return count_adenine(dna[1:])

dna_str = input("Enter the DNA Sequence:\n")
print(count_adenine(dna_str))