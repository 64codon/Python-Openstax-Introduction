def dna_combinations(N, combination=""):
  if N == 0:
    print(combination)
    return
  else:
    dna_combinations(N-1, combination+"A")
    dna_combinations(N-1, combination+"C")
    dna_combinations(N-1, combination+"G")
    dna_combinations(N-1, combination+"T")

dna_combinations(3)