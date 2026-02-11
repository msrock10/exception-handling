try:
    num1,num2=eval(input("Enter two numbers,seperated by comma: "))
    result=num1/num2
    print("Result:",result)
except ZeroDivisionError  :
    print("Error: Division by zero is not allowed.",)
except SyntaxError :
    print("Error: Invalid input format. Please enter two numbers separated by a comma.",)
except:
    print("wrong input")
else:
    print("no exception")
finally:
    print("This block will always execute.")