import arrow

birth = arrow.get(2007, 1, 12)
age = birth.humanize(only_distance=True, granularity=['year', 'month', 'day'])

print(f"You are {age} old")