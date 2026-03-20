#WAP to ask the user to enter names of their 3 favourite movies and store them in a list 
mov1= input("Enter name of first movie:")
mov2= input("Enter name of second movie:")
mov3= input("Enter name of third movie:")
list=[mov1,mov2,mov3]
print(list)

#WAP to check if a list contains a palindrome of elements
list=[1,2,3,2,1]
list_copy=list.copy()
list_copy.reverse()
if (list==list_copy):
    print("List is a palindrome")
else:
    print("List is not a palindrome")


#Tuples not done in class 