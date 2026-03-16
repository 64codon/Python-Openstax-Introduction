class GlucoseHistory:

  def __init__(self, readings):
    self.history = readings
  
  def __add__(self, other):
    if isinstance(other, GlucoseHistory):
      combined_list = self.history + other.history
      return GlucoseHistory(combined_list)
    
    elif isinstance(other, int):
      modified_list = self.history + [other]
      return GlucoseHistory(modified_list)
    
  def get_average(self):
    if len(self.history) == 0:
      return 0
    else:
      return sum(self.history)/len(self.history)
    
  def __gt__(self, other):
    if isinstance(other, GlucoseHistory):

      if self.get_average() > other.get_average():
        return True
      else:
        return False


reading_list1 = [110, 120, 105]
reading_list2 = [150, 90, 130]
integer = 20

my_history1 = GlucoseHistory(reading_list1)
my_history2 = GlucoseHistory(reading_list2)

print(my_history1 + my_history2)
print(my_history1 + 5)
print(my_history1 > my_history2)