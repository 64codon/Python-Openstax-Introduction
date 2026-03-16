class Pet():
    def display(self):
        print("Pet type: Bird")

# Define Bird class
class Bird(Pet):
    def display(self):
        print("Bird type: Finch")
# Define Finch class

bird_1 = Pet()
bird_1.display()
finch_1 = Bird()
finch_1.display()