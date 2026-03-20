#WAP to input name of the user and then find its length 
name= input("Please enter your name:")
print("The length of your name is:", len(name))

#WAP to find the occurance of $ in a string 
str= input("Please enter the string with $:")
print("Anzahl an $ in diesem Str:", str.count('$'))

#WAP to check if a number is odd or even 
num= int(input("Please enter the number of your choice:"))
if (num%2==0):
    print("The number is even")
else:
    print("The number is odd")

#WAP to find the greatest of 3 numbers entered by the user 
num1= int(input("Enter the first number:"))
num2= int(input("Enter the second number:"))
num3= int(input("Enter the third number:"))
if (num1>=num2 and num1>=num3):
    print("The greatest Number is",num1)
elif (num2>=num3):
    print("The greatest number is",num2)
else:
    print("The greatest number is", num3)

#WAP to find the greatest of 4 numbers entered by the user
num1= int(input("Enter the first number:"))
num2= int(input("Enter the second number:"))
num3= int(input("Enter the third number:"))
num4= int(input("Enter the fourth number:"))
if (num1>=num2 and num1>=num3 and num1>=num4):
    print("The greatest number is",num1)
elif (num2>=num3 and num2>=num4):
    print("The greatest nuber is", num2)
elif (num3>num4):
    print("The greatest number is",num3)
else:
    print("The greatest number is", num4)