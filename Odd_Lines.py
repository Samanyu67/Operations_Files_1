file = open('Codingal (1).txt', 'r')
file1 = open('Codingal (3).txt', 'w')

cont = file.readlines()
type(cont)
for i in range(1, len(cont)+1):
    if (i %2 != 0):
        file1.write(cont[i-1])
    
    else:
        pass

file1.close

file1 = open('Codingal (3).txt', 'r')
for line in file1.readlines():
    print(line)

file.close()
file1.close()