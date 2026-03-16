car_speed = int(input("Speedometer Reading (in mph): "))

if (car_speed >= 45) and (car_speed <= 75): # Separate the two condition operands with parenthesis for readability!
  print("Good driving!")
else:
  print("Please follow the speed limits.")