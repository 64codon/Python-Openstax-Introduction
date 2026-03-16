class VendingMachine:
  def __init__(self, num=0):
    self.count = num
    self.max = num

  def refill(self):
    self.count = self.max
    print("Refilled")

  def sell(self, order):
    self.count -= order
    print(f"Sold {order}")

  def print_stock(self):
    print(f"Current Stock: {self.count}")


stock = int(input())
vm = VendingMachine(stock)
vm.print_stock()
order_1 = int(input())
vm.sell(order_1)
vm.print_stock()
vm.refill()
vm.print_stock()