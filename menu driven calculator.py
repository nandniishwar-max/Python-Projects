print("-----------------------------------------------------------------------------------------------------")
print("                                     MENU DRIVEN CALCULATOR")
print("-----------------------------------------------------------------------------------------------------\n")
a=float(input("Enter 1st Number: "))
b=float(input("Enter 2nd Number: "))
print("-------------------------")
while True:
    print("~MENU~")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice=int(input("Enter your choice: "))
    print("-------------------------")
    if choice==1:
        print("The addition of ",a," and ",b," is ",a+b)
    elif choice==2:
        print("The subtraction of ",a," and ",b," is ",a-b)
    elif choice==3:
        print("The product of ",a," and ",b," is ",a*b)
    elif choice==4:
        if b != 0:
            print("Division of ",a," and ",b,": \n",
                  "Answer: ",a/b,"\n",
                  "Quotient: ",a//b,"\n",
                  "Remainder: ",a%b,"\n")
        else:
            print("Error! Division by zero is not allowed.")
    elif choice==5:
        print("Thank you for using menu driven calculator")
        break
    else: print("Invalid Choice, please try again")