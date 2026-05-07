def calc():
    operation=input("Enter operator:")
    num1=float(input("enter first number: "))
    num2=float(input("enter second number: "))
    if operation=='+':
        print(num1+num2)
    elif operation=='-':
        print(num1-num2)
    elif operation=='*':
        print(num1*num2)
    if operation=='/':
        print(num1/num2)
    calc()



