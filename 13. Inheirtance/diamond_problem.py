class Business:
    def process_order(self):
        print("Processing order")

class Restaurant(Business):
    def process_order(self):
        print("Processing meal order")

class OnlineMixin: # Change to mixin class
    def process_online(self):
        print("Connecting to server")

class FoodFast(Restaurant, OnlineMixin):
    def process_order(self):
        super().process_order()
        # Call mixin method
        self.process_online()
        print("Enjoy your FoodFast order")

franchise_1 = FoodFast()
franchise_1.process_order()

