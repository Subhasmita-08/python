student = ["Subhasmita",123,"CSE","ai-ml",6.7]
#print(student[0])
#print(student[2])
for item in student:
    print(item,end="")

fruits = ["apple","orange","pineapple"]
for item in fruits:
    print(item,end="")
fruits.pop()
print("|n After pop operation\n")


fruits.insert(1,"abd")
print("\n After insertion at 1st position")
print(fruits)
fruits.append("apple")

print(fruits)
print((fruits.index("apple")))
fruits.sort()
fruits[1] = "aaaa"
print(fruits)
print("apple" in fruits)


first_tuple =("dog","cat","horse")
print(type(first_tuple))



n= len(fruits)
i = 0
while(i<n):
    print(fruits[i], end="\t")
    i =+1

for i in range(10):
    if(i==3):
        continue
        print(f"the number is {i}")
        if(i==5):
            break
    




