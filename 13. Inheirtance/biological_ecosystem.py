# Base Class
class Organism:
  def __init__(self, species_name, energy_level=100):
    self.name = species_name
    self.energy = energy_level

  def metabolize(self):
    print(f"{self.name} is breaking down nutrients for energy.")

class BioluminescentMixin():
  def emit_light(self):
    print("Glowing brightly in the dark!")

# Subclass 1
class Fungus(Organism):
  def __init__(self, toxicity_level):
    super().__init__(species_name="Fungus")

    self.toxicity = toxicity_level

  def metabolize(self):
    print(f"{self.name} is absorbing nutrients from decay.")

# Subclass 2
class DeepSeaJellyFish(Organism, BioluminescentMixin):
  def __init__(self, tentacle_length):
    super().__init__(species_name="Deep-sea jellyfish")

    self.length = tentacle_length

  def metabolize(self):
    print(f"{self.name} is filter-feeding in the ocean currents.")

    super().metabolize()

fungus_1 = Fungus(5)
jelly_fish_1 = DeepSeaJellyFish(10)

fungus_1.metabolize()
print()

jelly_fish_1.metabolize()
jelly_fish_1.emit_light()
print()

ecosystem_grid = [fungus_1, jelly_fish_1]

for organism in ecosystem_grid:
  organism.metabolize()