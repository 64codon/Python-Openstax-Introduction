# Define print_area()

def print_area(b, h):
  area = (b * h) / 2
  print(f"Triangle area: {area}")

base = float(input())
height = float(input())
print_area(base, height)