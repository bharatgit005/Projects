try:
    num1 = float(input("enter num1:"))
    num2 = float(input("enter num2:"))
except ValueError:
    print("enter valid number")
else:
    print("sum of 2 numbers:", num1 + num2)
    print("difference of given 2 numbers: ", num1 - num2)
    if(num2 !=0):
        print("division of given numbers: ", num1/num2)
    else:
        print("cannot divide by zero")
    
    
