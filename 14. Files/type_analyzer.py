def get_type(word):
    # TODO return "int", "float", or "str"
    try:
        int(word)
        return("int")
    except ValueError:
        pass
    try:
        float(word)
        return "float"
    except ValueError:
        return "str"


if __name__ == "__main__":
   for line in open("C:\\Users\\karim\\Documents\\PyLearn\\14. Files\\text.txt"):
        for word in line.split():
            print(get_type(word), word, sep=": ")
