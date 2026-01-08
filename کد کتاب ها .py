file = open("books.txt","r")
lines = file.readlines()
for line in lines:
    title = line.strip()
    code = (title[0]) + str(len(title))
    print(code)
file.close()