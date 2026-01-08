file = open("pull_ups.txt")
n = int(input())
for i in range(n):
    line = file.readline().strip()
    print(line)
file.close()
    