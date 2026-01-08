names = ["mahdi" , "ali" , "mohsen"]
file = open("names.txt", "w+")
for name in names:
    file.write(name + "\n")
file.close()
file = open("names.txt" , "r")
c = file.read()
print(c)
file.close