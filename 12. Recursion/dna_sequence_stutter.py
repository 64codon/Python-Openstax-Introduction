def compress_sequence(seq):
  if (seq is None) or (len(seq) <= 1):
    return seq
  
  target_nucleotide = seq[0]
  sliced_seq = seq[1:]

  if target_nucleotide == sliced_seq[0]:
    sliced_seq.remove(target_nucleotide)
    return compress_sequence([target_nucleotide] + sliced_seq)
  else:
    return [target_nucleotide] + compress_sequence(sliced_seq)

seq = ['A', 'A', 'T', 'C', 'C', 'G', 'A']
print(compress_sequence(seq))