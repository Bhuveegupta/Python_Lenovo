"""n=input("Enter the number:") #Abkürzung for betrag abs()
def betrag(element):
    if element>=0:
        return element 
#print not written because we dont want to know what the element is, we only want to überprüfen. 
#When we would like to überprüfen, we will normally print the function 
    else:
        return -element"""

lst=[1,2,3,4,5,6]
def lit(lst):
    lt=[] #list()
    for i in lst:
        #i+=1 #wird element in aktuelle liste nicht verändert 
        lt.append(i+1)
    return lt
print(lit(lst))