# TODO: Add the import statement.
import math

a = float(input("Value of a? "))
b = float(input("Value of b? "))
c = float(input("Value of c? "))

x1 = (-b+math.sqrt(b**2-4*a*c))/(2*a) # TODO: Replace with plus formula.
x2 = (-b-math.sqrt(b**2-4*a*c))/(2*a)  # TODO: Replace with minus formula.

print("Solutions:", x1, "and", x2)