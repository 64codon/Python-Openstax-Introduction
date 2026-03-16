prices = {"apple": 1.99, "banana": 0.99, "orange": 2.49, "pear": 1.79}

# Create a dictionary of euro_prices
prices_euro = {product: value*0.85 for product, value in prices.items()}

# Print the content of the dictionary after the population
print(prices_euro)