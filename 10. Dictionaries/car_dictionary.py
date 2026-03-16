dict_cars = {}

dict_cars["Mustang"] = 10
dict_cars["Volt"] = 3

print(dict_cars)

dict_cars.update({"Mustang": 2})
del dict_cars["Volt"]

print(dict_cars)