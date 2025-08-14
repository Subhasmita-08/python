def add_numbers(num1,num2):
    return num1+num2
def subtract_numbers(num1,num2):
    return num1-num2
def divide_numbers(num1,num2):
    if num2==0:
        return num1/num2
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))
p=add_numbers(number1,number2)
q=subtract_numbers(number1,number2)
r=divide_numbers(number1,number2)
print(f"sum: {p}")
print(f"difference: {q}")
print(f"division:  {r}")
      

 









 





