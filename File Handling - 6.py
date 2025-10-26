#1 line
file = open('Codingal.txt', 'r')
print("Reading first line...")
print(file.readline())
file.close

#3 line........................................
file = open('Codingal.txt', 'r')
print("Reading the first 3 lines..........................................................................")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

# looping lines
file = open('Codingal.txt', 'r')
print("Looping through the lines.....................................................")
for line in file:
    print(line)
file.close()
