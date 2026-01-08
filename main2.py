number=int(input("Enter a number"))
for i in range(number):
    for j in range(i+1):
        print(j+1,end=" ")
    print()