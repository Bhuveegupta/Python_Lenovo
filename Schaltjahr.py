# 26. September Entscheidungen Donnerstag 
jahr= int(input("Bitte geben Sie das Jahr:"))
if jahr % 4==0:
    if jahr % 100==0: 
        if jahr % 400==0:
            print("Es ist ein Schaltjahr")
    else:
        print("Es ist ein Schaltjahr")
        
else:
    print("Es ist kein Schaltjahr")