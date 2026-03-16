def donate(amount=5, msg="", name="Anonymous"):
  print(f"{name} donated {amount} credits: {msg}")

donate()
donate(10, "gg", "Billy")
donate(msg="Great stream!", name="Little Timmy")