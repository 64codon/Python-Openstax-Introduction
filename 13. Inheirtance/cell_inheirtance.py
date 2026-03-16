class Cell:
  def __init__(self, species):
    self.species = species

class Macrophage(Cell):
  def __init__(self, species, target_pathogen):
    self.species = species
    self.target_pathogen = target_pathogen
  
  def phagocytosis(self):
    print(f"The {self.species} macrophage is attacked the {self.target_pathogen}")

cell = Cell("Homosapien")
macrophage = Macrophage(cell.species, "Bacterial Cell")

macrophage.phagocytosis()