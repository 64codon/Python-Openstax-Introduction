# Level 0 (The Grandparent/Base Class)
class Cell():
  def __init__(self, x, y, health=100):
    self.x = x
    self.y = y
    self.health = health

  def take_damage(self, amount):
    self.health -= amount
    if self.health <= 0:
      print("The cell's health has been fully depleted.")
    else:
      print(f"The cell's health is currently {self.health}")

# Level 1 (The parent)
class SomaticCell(Cell):
  def __init__(self, x, y, tissue_type):
    super().__init__(x, y)

    self.tissue_type = tissue_type

class ImmuneCell(Cell):
  def __init__(self, x, y, radius):
    super().__init__(x, y)

    self.patrol_radius = radius

# Level 2 (The child)
class Neuron(SomaticCell):
  def __init__(self, length, x, y, tissue_type="unspecified"):
    super().__init__(x, y, tissue_type)

    self.axon_length = length

  def fire_signal(self):
    print(f"{self.tissue_type} neuron signal fired along an axon of {self.axon_length} length units.")

class Macrophage(ImmuneCell):
  def __init__(self, x, y, radius, target):
    super().__init__(x, y, radius)

    self.pathogen_target = target

  def engulf(self):
    print(f"Engulfing {self.pathogen_target} within radius {self.patrol_radius} length units")


neuron_1 = Neuron(5, 10, 20, "Central Nervous")
macrophage_1 = Macrophage(15, 22, 10, "Bacteria")

neuron_1.fire_signal()
macrophage_1.engulf()

print()

neuron_1.take_damage(40)
macrophage_1.take_damage(40)