#WAP to print the length of a list 
cities=[]

num=int(input("Enter the number of elements in the list:"))
for i in range(0,num):
    element=input("Enter the element:")
    cities.append(element)
    i+=1

print(cities)

def len_list(list):
    print(len(list))

def show_list(list):
    for i in list:
        print(i, end=" ")


len_list(cities)
show_list(cities)

#WAF to find the factorial of n (n is the parameter)
n=int(input("Enter the number:"))

def fac_cal(num):
    fak=1
    for i in range(1,n+1):
        fak*=i
    print(fak)
    return fak
fac_cal(n)

#WAF to convert USD to INR
n=float(input("Enter the amount in USD:"))
def cal_usd(num):
    conv= n*84.39 
    print("The amount in INR is",conv)
    return conv

cal_usd(n)

#WAF 
n=int(input("Enter a number:"))
def even_odd(num):
    if num%2==0:
        print("EVEN")
    else:
        print("ODD")
    return num 

even_odd(n)

#WAF to calculate factorial through func 
n=int(input("Enter the number"))
def fac_cal(num): 
    if (num==1 or num==0):
        return 1
    return num * fac_cal(num-1)
    
print(fac_cal(n))

"""factorial is recursiv because the value
of factorial relys on its previous number"""

#WARF to calculate the sum of first n natural nums 
n=int(input("Enter the number:"))
def sum_nat(num):
    if (num==0):
        return 0
    return num + sum_nat(num-1)

print (sum_nat(n))

#WARF to print all elements in a list 
def print_list(list,indx=0):
    if (indx== len(list)):
        return 
    print (list[indx])
    print_list(list,indx+1)
fruits= ["mango","litchi","apple","banana"]
print_list(fruits)

#-----------------------------------------------------
name= "Bhuvee Gupta"
start= "Bhuvee"
def beginnt_mit(s , anfang) :
    index = 0
 # die folgende Zeile ist optional :
    if len(anfang)>len(s) :
        return False
    for c in anfang:
        if c != s[index ]:
            return False
        index+=1
    return True
print(beginnt_mit(name, start))








