dna_sequence = "CCGTATGCAT"
target = "ATG"

for i in range(len(dna_sequence) - len(target) + 1):
  if ((dna_sequence[i]) + (dna_sequence[i+1] + dna_sequence[i+2])) == "ATG":
    print(f'The "ATG" cadon appears at index ({i}) of the string')