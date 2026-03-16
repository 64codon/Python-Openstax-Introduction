def terms():
  acceptance_status = input("Do you accept the terms and conditions? (Y/N):")
  if acceptance_status == "Y":
    accepted()
  else:
    rejected()

def accepted():
  print("Thank you for accepting the terms.")

def rejected():
  print("You have rejected the terms. Thank you.")

num_user = int(input("How many users?: "))

for user in range(num_user):
  terms()