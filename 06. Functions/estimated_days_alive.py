def days_alive(years):
  days = round(years * 365.24)
  return days

age_yy = int(input("Age (In Years): "))
print(f"You have been alive about {days_alive(age_yy)} days.")
