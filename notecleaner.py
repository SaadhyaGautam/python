characters = int(int(input("How many characters to preview?"))) # 7

file = open("notes.txt", "r")

print(file.read(characters))


file.close()




file = open("notes.txt","r")
lines = file.readlines()
print(lines)
file.close()
print("Total lines:",len(lines))

print()

for i in range(len(lines)):

    print(lines[i].strip())



word = input("skip lines starting with:") #Coding
file = open("notes.txt","r")


for line in file:

    if line.startswith(word):
        print("skip",line.strip())
    else:
        print("keep",line.strip())