import math

r = float(input("radius? "))
h = float(input("height? "))

area = (math.tau * r * h) + (2 * math.pi *math.pow(r, 2))
volume = math.pi * math.pow(r, 2) * h 

print("Area:", round(area, 2))
print("Volume:", round(volume, 2))