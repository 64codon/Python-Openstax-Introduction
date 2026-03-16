def laundromat_info():
  print("Liam's Laundry")
  print("7a - 11p")
  washers_open()
  dryers_open()

def washers_open():
  washer_count = int(input())
  print(f"  Open washers: {washer_count}")

def dryers_open():
  dryers_count = int(input())
  print(f"  Open dryers: {dryers_count}")

laundromat_info()