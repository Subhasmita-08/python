# # WAP to print your name and roll no.
# print("Name: Subhasmita dash \n""Roll no: 123CS0162") 


# # wap TO accept two numbers and add,substract,and divide them
# a=print(input("Enter 1st number:"))
# b=print(input("Enter 2nd number:"))
# print("addition:",a+b)
# print("substraction:",a-b)
# print("multiplication:",a*b)
# print("division:",a/b)

#WAP to accept two strings and concate them
str1 ="my name is subhasmita dash."
str2 ="my roll no. is 123cs0162"
print(str1+" "+str2)

#WAP to accept three numbers and find the greatest among three numbers
x = int(input("Enter the 1st element:"))
y = int(input("Enter the 2nd element:"))
z = int(input("Enter the 3rd number:"))

if(x>y):
    if(x>z):
        print(x,"is largest")
    else:
        print(z, "is largest")

elif(y>z):
    print(y, "is largrst")

else:
    print(z,"is largest")

#WAP to print :india is the best" 10 times
for i in range(10):
    print("India is best")

#WAP  to  print first n elements of the fibonaci series

#0,1,2,3,5,8,13,21,.......
a,b=0,1
print("how many numbers")
n = int(input("Enter the size"))
print(a)
print(b)
for i in range(n-2):
    print(a+b)
    a,b=b,a+b
                                                                                                                                   


    





