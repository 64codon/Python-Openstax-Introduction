"""Functions that convert metric and imperial units."""

def cel2fah(c):
  """Converts a temperature in Celsius to Fahrenheit."""
  f = 9/5 * c + 32
  return f

def fah2cel(f):
  """Converts a temperature in Fahrenheit to Celsius."""
  c = 5/9 * (f - 32)
  return c

def km2mi(km):
  """Converts a distance in kilometers to miles."""
  mi = km / 1.60934
  return mi

def mi2km(mi):
  """Converts a distance in miles to kilometers."""
  km = mi * 1.60934
  return km

# Testing the defined functions in the module
if __name__ == "__main__":

  for i in range(0, 21, 5):
    print(f"{i} C is {round(cel2fah(i))} F")
  
  print()
  for i in range(20, 41, 5):
    print(f"{i} F is {round(fah2cel(i))} C")

  print()
  for i in range(1, 6):
    print(f"{i} km is {round(km2mi(i), 1)} mi")

  print()
  for i in range(5, 10):
    print(f"{i} mi is {round(mi2km(i), 1)} km")