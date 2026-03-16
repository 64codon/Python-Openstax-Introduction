# Define classes
class Polygon():
  def p_disp(self):
    print("Object is a Polygon")

class Rectangle(Polygon):
  def r_disp(self):
    print("Object is a Rectangle")
  
class Square(Rectangle):
  def s_disp(self):
    print("Object is a Square")

# Create instances of Polygon, Rectangle, and Square
polygon = Polygon()
rectangle = Rectangle()
square = Square()
# Call accessible methods
polygon.p_disp()
print()
rectangle.p_disp()
rectangle.r_disp()
print()
square.p_disp()
square.r_disp()
square.s_disp()