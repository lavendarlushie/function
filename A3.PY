def add(x,y):
    return x+y

def sub(x,y):
    return(x-y)

def mul(x,y):
    return(x*y)

def div(x,y):
    return(x/y)


num1=int(input("Enter first number"))
num2=int(input("Enter second number"))

print("1. Addition \n 2. Subsctraction \n 3. Multiplication \n 4. Division")

choice=input("Choose one opreation")


if choice=="1":
    print(num1,"+",num2," = ", add(num1,num2))
elif choice=="2":
    print(num1,"-",num2," = ", sub(num1,num2))
elif choice=="3":
    print(num1,"x",num2," = ", mul(num1,num2))
elif choice=="4":
    print(num1,"/",num2," = ", div(num1,num2))
else:
    print("Invalid choice!")