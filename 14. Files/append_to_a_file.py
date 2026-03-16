fileobj = open("out.log", 'a')
fileobj.write("\nHello Wor-")
fileobj.write("\nAw, man. This is another file. Let me grab my hat and coat and take my leave.")
fileobj.close()

fileobj = open("out.log")
print(fileobj.read())
fileobj.close()