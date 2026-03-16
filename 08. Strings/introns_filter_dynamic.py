dna_sequence = "ATGIIIIGCTAAIIIITGA"
# Remove indices 3-7 (The first 'IIII') 
# AND indices 12-16 (The second 'IIII')
introns = [[3, 7], [12, 16]]

# Initialize empty string object
clean_dna_sequence = ""

# Iterate over each character in dna_sequence
for i in range(len(dna_sequence)):
  is_Flagged = False # Default boolean value for flagging characters

  for n in range(len(introns)): # Should be 0 or 1
    # Deduce the start and end of the flagged numerical range
    start = introns[n][0]
    end = introns[n][1]

    if i in range(start, end): # Check if i is in the flagged range
      is_Flagged = True

  if not is_Flagged:
    clean_dna_sequence += dna_sequence[i]


print(clean_dna_sequence)