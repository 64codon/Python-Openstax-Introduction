def arrange_filters(N, source_station, target_station, temp_station):
  # The last step in the problem-solving algorithm
  # N == 1 refers to the smallest, finest filter
  if N == 1:
    print(f"Filter {N} is moved from {source_station} to {target_station}")
    return
  
  # Swap the target station with the buffer station
  # This physically moves a tube from station A to station B
  arrange_filters(N-1, source_station, temp_station, target_station)
  print(f"Filter {N} is moved from {source_station} to {target_station}")

  # Swap the source station with the buffer station
  # Move the tube to the target station from the buffer station 
  arrange_filters(N-1, temp_station, target_station, source_station)

num_filters = int(input("Enter the number of filters: \n"))
print(arrange_filters(num_filters, 'Station A', 'Station C', 'Station B'))