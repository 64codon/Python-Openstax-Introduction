def three_towers_me(N, source_tower, dest_tower, temp_tower):
   if N == 1:
    print(f"Move ring 1 fromn tower {source_tower} to tower {dest_tower}")
    return # Exit the function

   three_towers_me(N-1, source_tower, temp_tower, dest_tower)
   print(f"Move ring {N} from tower {source_tower} to tower {dest_tower}")

   three_towers_me(N-1, temp_tower, dest_tower, source_tower)

three_towers_me(3, 't1', 't3', 't2') # t1, t2, t3 are the towers
