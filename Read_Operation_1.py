file = open('Codingal (1).txt', 'r')
print(file.read())
file.close()

file = open('Codingal (1).txt', 'r')
print(file.read(8))
file.close()

file = open('Codingal (1).txt', 'a')
file.write("Thank You for Listening")
file.close()