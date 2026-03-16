codon_to_amino_acid = {
    "ATG": "Methionine",
    "GGC": "Glycine",
    "CGC": "Arginine",
    "TAA": "STOP"
}

# Contains valid codons, but also "NTG" and "NNN"
messy_dna_sequence = "ATGNTGGGCCGCNNNTAA"
clean_protein_list = []

for i in range(0, len(messy_dna_sequence) - 2, 3):
  dna_codon = messy_dna_sequence[i:i+3]
  translated_protein = codon_to_amino_acid.get(dna_codon)
  if translated_protein is not None:
    clean_protein_list.append(translated_protein)

print(clean_protein_list)