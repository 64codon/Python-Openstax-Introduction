# Define Instrument class
class Instrument():
  def __init__(self, owner='unknown'):
    self.owner = owner + "!"

# Define Woodwind class
class Woodwind(Instrument):
  def __init__(self, owner='unknown', material='wood'):
    super().__init__(owner) # Inherit attributes from the superclass
    self.material = material

# Define String class
class String(Instrument):
  def __init__(self, owner='unknown', num_strings=4):
    super().__init__(owner) # Inherit attributes from the superclass
    self.num_strings = num_strings

flute_1 = Woodwind()
cello_1 = String()

print(f"This flute belongs to {flute_1.owner} and is made of {flute_1.material}")
print(f"This cello belongs to {cello_1.owner} and has {cello_1.num_strings} strings")