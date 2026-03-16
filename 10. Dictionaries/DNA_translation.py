# Our translation map
codon_to_amino_acid = {
    "ATG": "Methionine",
    "GGC": "Glycine",
    "CGC": "Arginine",
    "TAA": "STOP"
}

# The sequence to translate
dna_sequence = "ATGGGCCGCCGCTAA"
translated_protein_list = []

for i in range(0, len(dna_sequence), 3):
  dna_codon = dna_sequence[i:i+3]
  translated_protein = codon_to_amino_acid.get(dna_codon)
  # The .get() function will return None if the codon iterated over is not in the dictionary
  if translated_protein is not None:
    translated_protein_list.append(translated_protein)

print(translated_protein_list)
