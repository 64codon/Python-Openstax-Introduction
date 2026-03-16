# A list of book titles
book_list = ["Pachinko", "A Hitchhiker's Guide to the Galaxy", "Moby Dick", "Beloved", "A Farewell to Arms", "Anna Karenina", "The Golden Notebook"]

filtered_list = [b for b in book_list if b[0] == "A"]
filtered_list.sort()

print(filtered_list)