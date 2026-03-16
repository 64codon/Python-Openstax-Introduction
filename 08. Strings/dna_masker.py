dna = "ATGCGAT"
bad_sites = [2, 5]

polished_dna = ""

for i in range(len(dna)):
  # Notice that value positions in strings and the range() function are both 0-indexed 
  if i not in bad_sites:
    polished_dna += dna[i]
  else:
    polished_dna += "N"

print(polished_dna)