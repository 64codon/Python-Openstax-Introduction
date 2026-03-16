class Biomarker:
  def __init__(self, name, value, unit):
    self.name = name
    self.value = value
    self.unit = unit
  
  def __str__(self):
    return(f"{self.name}: {self.value} {self.unit}")
  
  def __add__(self, other):
    if isinstance(other, Biomarker):
      return Biomarker("Combined: ", self.value + other.value)
    elif isinstance(other, int):
      return Biomarker(self.name, self.value + other, self.unit)