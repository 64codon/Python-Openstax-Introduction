temp = float(input("Enter the temperature: "))
unit = input("Enter the unit (f or c): ") # f for Fahrenheit or c for Celsius

if unit == "f":
  new_temp = (temp - 32) * 5/9
  new_unit = "c"

if unit == "c":
  new_temp = (temp * 9/5) + 32
  new_unit = "f"

print(temp, unit, "is converted to", new_temp, new_unit)