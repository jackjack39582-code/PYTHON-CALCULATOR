num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
print("choose operation: +,-,*,/")
op = input("Enter operator:")
if op =='+' : 
         print("Result:",num1+num2)
elif op == '-' :
         print("Result:",num1-num2)
elif op == '*' :
         print("Result:",num1*num2)
elif op =='/' :
         print("Result:",num1/num2)
else :
         print("e1003!")
