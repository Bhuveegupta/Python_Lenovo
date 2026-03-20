#WHILE LOOP iteration on the index and not the element 
#Print numbers from 1 to 100 
i=1
while (i<=100):
    print(i)
    i+=1

#Print numbers from 100 to 1
i=100
while (i>=1):
    print(i)
    i-=1

#Print the multiplication table of a number n 
n=int(input("Enter the number:"))
i=1
while (i<=10):
    print(i*n)
    i+=1

#Print the elements of the following list using a loop 
list=[]
i=1
while (i<=10):
    list.append(i**2)
    i+=1
print(list)

#Print the elements of the following list using a loop 
#Traversing in a list, accessing each element of the list 
list=[1,4,9,16,25,36,49,56,64,81,100]
i=0
while (i<len(list)):
    print(list[i])
    i+=1

#Search for a number x in the following list 
list=[1,4,9,16,25,36,49,56,64,81,36,100]
x=36
i=0 #initialization 
while (i<len(list)):
    if (list[i]==x):
        print("Found at index",i)
    else:
        print("Finding..")
    i+=1

#FOR LOOP

#Print the elements of the following list using a loop
list=[1,4,9,16,25,36,49,64,81,100]
for i in list:
    print(i)

#Search for a number x in this tuple using loop 
list=[1,4,9,16,25,36,49,64,81,100]
x=49 #linear search
idx=0 
for i in list:
    if (i==x):
        print("Found at",idx)
        break
    idx+=1

#Print numbers from 1 to 100 
for i in range(1,101):
    print(i)

#Print numbers from 100 to 1
for i in range(100,0,-1):
    print(i)

#Print multiplication table of a number n 
n=5
for i in range(1,11):
    print(i*5)

#Pass statement we have not done in class 

#WAP to find the sum of first n numbers 
n= int(input("Enter the number:"))
i=0
sum=0
while (i<=n):
    sum+=i
    i+=1
print(sum)

#WAP to find the factorial of first n numbers 
n=5
fak=1 #120
for i in range(1,n+1):
    fak*=i
print(fak)

#erste 100 fibonnaci Zahlen mit while loop 
#fib=[1,1,2,3,5,8,13,21,34,55,89,144]
i=2
fib=[1,1]
while (i<100): #since there are 2-1 so the 99th index would be the 100th term
    n= fib[i-1]+fib[i-2]
    fib.append(n)
    i+=1
print(fib)
print(fib[99])

#erste 100 fibonnaci Zahlen mit for loop
fib=[1,1]
for i in range(98):
    fib.append(fib[-1]+fib[-2])
print(fib)
print(fib[99])

#erste 100 Recamann Zahlen mit for loop 
reca=[0]
for i in range(1,100): #99th term is the 100th term because loop starts from 0
    if ((i-1)-i)>0 and ((i-1)-i) not in reca:
        reca.append((i-1)-i)
    else:
        reca.append((i-1)+i)
print(reca)

#Sieb des erothens 








