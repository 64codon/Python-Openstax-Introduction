# Get the type of meal and the meal number
meal = input("Meal Choice: ")
meal_num = int(input("Meal Number (1 - 3): "))
# Initially set meal_choice as false
meal_choice = 0

# Menu Options
lunch_menu = ["Caesar Salad", "Spicy Chicken Wrap", "Butternut Squash Soup"]
dinner_menu = ["Baked Salmon", "Turkey Burger", "Mushroom Risotto"]

# Determine if the inputs are acceptable
# Choose the meal from a list
if (1 <= meal_num <= 3) and (meal == "lunch" or meal == "dinner"):
  if meal == "lunch":
    meal_choice = lunch_menu[meal_num - 1]
  else:
     meal_choice = dinner_menu[meal_num - 1]
else:
   print("Error: Recheck your meal choice and number!")

# Determine whether meal_choice is true
is_chosen = bool(meal_choice)

# Print the meal choice
if is_chosen:
   print()
   print(f"Your Order: {meal_choice}")