def terms():
  acceptance_status = input("Do you accept the terms and conditions? (Y/N): ")
  if acceptance_status == "Y":
    print("Thank you for accepting")
  else:
    print("Have a good day")

num_users = int(input("Number of Users: "))

while num_users > 0:
  terms()
  num_users -= 1