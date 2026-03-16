class Biomarker:
  def __init__(self, name, value):
    self.name = name
    self.value = value
  
  def __str__(self):
    return(f"{self.name}: {self.value} mg/dl")
  
  def __add__(self, other):
    if isinstance(other, Biomarker):
      return Biomarker("Combined: ", self.value + other.value)
    elif isinstance(other, int):
      return Biomarker(self.name, self.value + other)
    
# --- Testing Code ---
reading1 = Biomarker("Glucose", 110)
reading2 = Biomarker("Glucose", 120)

# Test Case 1: Adding two objects
summary = reading1 + reading2 
print(summary) # Should show: Combined: 230 mg/dL

# Test Case 2: Adding an integer correction
corrected = reading1 + 15
print(corrected) # Should show: Glucose: 125 mg/dL