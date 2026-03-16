def battle_royale():
  num_teammates = int(input("Number of Players in the Party: "))
  remaining_teammates = (3 - num_teammates)
  find_teammates(remaining_teammates)
  print()
  print("Match starting . . .")

def find_teammates(remaining):
  print("Finding", remaining, "player(s)...")

def practice():
   select_map = input("Select a Map: ")
   print()
   print(f"Launching practice on {select_map}")

game_mode = input("Select a Game Mode: ")

if game_mode == "br":
   battle_royale()
else:
   practice()