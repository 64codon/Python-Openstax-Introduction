# Keep reading/storing input until a blank line.
food = []
while True:
    line = input()
    if line == "":
        break
    food.append(line)

# Repeat back the order, separated by commas.
if len(food) == 0:
    print("You ordered nothing")

elif len(food) == 1:
    print(f"You ordered {food[0]}")

elif len(food) == 2:
    print(f"You ordered {" and ".join(food)}")

else:
    # I don't even know what I did here, but it works.
    print(f"You ordered {", ".join(food[:-1])}, and {food[-1]}")
