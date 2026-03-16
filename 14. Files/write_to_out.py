fileobj = open("out.txt", 'w')
fileobj.write("Hello Worl- Oh, wait.. This is just a file. Well, Hello File!")
# If we want to read the file, we still must close it after writing to ensure changes have been saved.
fileobj.close()

fileobj = open("out.txt")
print(fileobj.read())
fileobj.close()