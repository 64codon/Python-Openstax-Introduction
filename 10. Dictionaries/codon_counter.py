dna_sequence = "ATGCGCATGCGCTAATAAGGC"
dict_codon = dict()

# Iterate over a set of 3 characters in the string
for i in range(0, len(dna_sequence) - 2, 3):
  # Concatenate the string for each 3-character codon
  codon_string = dna_sequence[i:i+3]
  # Add the codon to the dictionary
  # Update the unique codon if it's given by the 3-character string again
  dict_codon[codon_string] = (dict_codon.get(codon_string, 0) + 1)

print(dict_codon)