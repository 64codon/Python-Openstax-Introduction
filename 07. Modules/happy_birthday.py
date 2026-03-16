from datetime import date

def birthday_to_today():
  """Calculate the difference between them using the datetime module"""

  # Get user inputs for the date
  print("Please enter your birthday: ")
  bd_yyyy = int(input("  Enter YYYY: "))
  bd_mm = int(input("  Enter MM: "))
  bd_dd = int(input("  Enter DD: "))
  print()

  # Store the user's birthday date in memory
  birthday_date = date(bd_yyyy, bd_mm, bd_dd)

  # Store today's date in memory
  # Get today's date using the datetime module
  today_date = date.today()

  time_delta = today_date - birthday_date
  return birthday_date, today_date, time_delta

def user_age(bd_date, now_date, delta):
  """Displays the user age in seconds, days, and years."""
    # Print the user's birthday date and today's date
  print(f"Your birth date: {bd_date}")
  print(f"Today's date is: {now_date}")
  print()
  print(f"You were born {delta.days} days ago")
  print(f"(that is {int(delta.total_seconds())} seconds)")
  print()
  age_yy = delta.days // 365
  print(f"You are about {age_yy} years old")

# Plugs in the difference between the two dates into a function to computer the number of days, seconds, and years lived
bd_date, now_date, delta_date = birthday_to_today()
user_age(bd_date, now_date, delta_date)