n=5
def fact(n):
    if n<0:
        print("please enter a valid number")
        return -1 
    elif n==0 or n==1: #base conditon
        return 1
    else:
        return n*fact(n-1)   #recursive call
    #5*fact(4) ->5*4*fact(3) -->5*4*3*fact(2)
    #5*4*3*2*fact(1) ->5*4*3*2*1*=120

print("The factorial of 5 is =",fact(5))

