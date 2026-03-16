class Dessert:
    def __init__(self):
        self.ingredients = ["butter", "sugar", "eggs", "flour"]

# Define Child class
class Cupcake(Dessert):
    def __init__(self):
        self.ingredients = ["butter", "sugar", "eggs", "flour"]
        self.frosting = "buttercream"

    def display(self):
        print(f"Made with {self.ingredients} and topped with {self.frosting} frosting")

bday_cake = Cupcake()
bday_cake.display()