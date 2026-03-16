"""SLAYING IN DA BAKERY ^_^

Evaluates how much ingredients you need
for baking loaves of bread.
"""

# Fetch Information
bread_weight = float(input("Weight Of The Bread: "))
serving_size = float(input("Serving Size: "))
num_guests = int(input("Number of People: "))

# Evaluate Information
num_loaf = (serving_size * num_guests)/bread_weight

# Recipe
yeast = 1.5*num_loaf
salt = 1.5*num_loaf
sugar = 1.5*num_loaf
flour = 2.5*num_loaf
starter = 2*num_loaf
water = 0.5*num_loaf

# Print the required ingredients
print("For", num_guests, "people, you will need", 
      num_loaf, "loaves of bread")
print()
print("  ", yeast, "teaspoons instant yeast")
print("  ", salt, "teaspoons of table salt")
print("  ", sugar, "teaspoons of white sugar")
print("  ", flour, "cups of all-purpose flour")
print("  ", starter, "cups of sourdough starter")
print("  ", water, "cups of lukewarm water")