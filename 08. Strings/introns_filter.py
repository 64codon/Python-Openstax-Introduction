dna_sequence = "ATGIIIIGCTAAIIIITGA"
# Remove indices 3-7 (The first 'IIII') 
# AND indices 12-16 (The second 'IIII')
introns = [[3, 7], [12, 16]]

# Initialize empty string object
clean_dna_sequence = ""
is_flagged = False
intron_list_index = 0

# Iterating over the index of each character in the string
for i in range(len(dna_sequence)):
  if i in range(introns[0][0], introns[0][1]) or i in range(introns[1][0], introns[1][1]):
    continue
  else:
    clean_dna_sequence += dna_sequence[i]

print(clean_dna_sequence)