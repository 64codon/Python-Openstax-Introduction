import area
import math

def cone(radius, height):
    """Gets the volume of a cone."""
    return math.pi * radius**2 * height/3

def sphere(radius):
    """Gets the volume of a sphere."""
    return 4/3 * math.pi * radius**3

# A bouncy ball is 2 inches in diameter.
area_sphere = area.sphere(1)
volume_sphere = sphere(1)
print("Bouncy ball area:", round(area_sphere))
print("Bouncy ball volume:", round(volume_sphere))

# A cone hat is 10 inches in diameter and 8 inches tall.
area_cone = area.cone(5, 8)
volume_cone = cone(5, 8)
print("Cone hat area:", round(area_cone))
print("Cone hat volume:", round(volume_cone))
