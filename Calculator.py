
while True:
  
    print("1.add 2.sub 3.mul 4.div")

    choice=input("Enter Your Choice:")

    a=int(input("Enter number A:"))
    b=int(input("Enter number B:"))

    if(choice=="1"):
        print(a+b)
    elif(choice=="2"):
        print(a-b)
    elif(choice=="3"):
        print(a*b)
    elif(choice=="4"):
        print(a/b)
    else:
        print("Invalid choice")

    again=input("Do you want to continue? yes/no:")

    if again=="no":
        break
        

