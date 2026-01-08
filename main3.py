number=int(input("Enter your number"))
for i in range(1,number+1,2):
    spaces=(number-i)//2
    print(" "*spaces,end="")
    for j in range(1,i+1):
        print(j,end="")
    print()
for i in range(number-2,0,-2):
    spaces=(number-i)//2
    print(" "*spaces,end="")
    for j in range(1,i+1):
        print(j,end="")
    print()