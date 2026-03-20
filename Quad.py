# Lexion- Werte und Variabeln 25. Sept Mittwoch 
a=int(input("Bitte geben Sie die erste Koeffizeint an:"))
b=int(input("Bitte geben Sie die zweite Koeffizeint an:"))
c=int(input("Bitte geben Sie die dritte Koeffizeint an:"))
det= (b*b)-(4*a*c)
root_1= (-b+det**0.5)/(2*a)
root_2= (-b-det**0.5)/(2*a)
if det==0:
    print ("Die Lösungen/gleiche Nullstellen sind:", root_1, root_2)
elif det<0:
    print ("Die Gleichung hat Komplexe Nullstellen", root_1, root_2) 
else:
    #wenn det>0
    print("Gleichung hat reale und unterschiedlich Nullstellen", root_1, root_2)
# /n kann man ergebnis in next line präsentieren 
#divmod(), % modulu are for ganzzahlige division 