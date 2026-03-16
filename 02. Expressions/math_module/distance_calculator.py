import math

x1 = float(input("x-coordinate of the first point"))
y1 = float(input("y-coordinate of the first point"))
x2 = float(input("x-coordinate of the second point"))
y2 = float(input("y-coordinate of the second point"))

distance = round(math.sqrt((x2-x1)**2 + (y2-y1)**2), 2)
print("The distance is", distance, "length units")

#math module functions always return a float
#math.pow returns a float, while the ** operator returns an integer.
#trigonometric functions in the math module are defined by their limits
