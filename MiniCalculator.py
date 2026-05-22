def calc(n1,n2,op):
    if op=="+" :
        return n1+n2
    elif op=="-":
        return n1-n2
    elif op=="*":
        return n1*n2
    elif op=="/":
        return n1/n2
    return "invalid"

num1=int(input("Enter num1 :"))
#print("+\n-\n*\n/")
choice="y"
result=0
while choice != "x":
    if choice=="y":
        num2=int(input("Enter num2 :"))
        print("\n+\n-\n*\n/\n")
        ope = input("pick an operation :")
        result=calc(num1,num2,ope)
        print(f"{num1} {ope} {num2} = {result}")
        num1=result
        choice=input(f"Enter 'y' to continue calculation with {result} or 'n' for a new one and 'x' to end :")
    elif choice=="n" :
        num1 = int(input("Enter num1 :"))
        print("+\n-\n*\n/")
        ope = input("pick an operation :")
        num2 = int(input("Enter num2 :"))
        result = calc(num1, num2, ope)
        print(f"{num1} {ope} {num2} = {result}")
        num1 = result
        choice = input(f"Enter 'y' to continue calculation with {result} or 'n' for a new one and 'x' to end :")

