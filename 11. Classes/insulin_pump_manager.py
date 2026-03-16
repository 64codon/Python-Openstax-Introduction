class InsulinPump:
  MAX_CAPACITY = 300

  def __init__(self, units):
    self.reservoir_level = units

    while self.reservoir_level > InsulinPump.MAX_CAPACITY:
      print("Error: Reservoir Overflow")
      self.reservoir_level = int(input("Check Reservoir and Adjust Volume: "))

  def bolus(self, dose):
    if dose <= self.reservoir_level:
      self.reservoir_level -= dose
      return True
    else:
      return False
    
  def refill(self):
    self.reservoir_level = InsulinPump.MAX_CAPACITY

  def __str__(self):
    return f"Pump Status: {self.reservoir_level}/{InsulinPump.MAX_CAPACITY} Units Remaining"


level = int(input("Insulin in the reservoir: "))
my_pump = InsulinPump(level)

success = False
while not success:
  num_units = int(input("Enter the number of units: "))
  success = my_pump.bolus(num_units)
  if not success:
    print("Insufficeint Insulin. Please readjust the dose accordingly: ")

print(my_pump)