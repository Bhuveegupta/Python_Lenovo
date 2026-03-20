# Lexion- Werte und Variabeln (Im Unterricht Donnerstag 12. September )
print ("Bitte geben Sie die Temperatur in Fahrenheit:",end='')
# input() nimmt nur string und nicht Zahlen, also wir müssen Umwandeln 
# end= allows you to give the input next to the line and not in the next line 
# sep= is also another function which can be used to seperate the inputs 
Temperatur= input()
u= float(Temperatur)
celsius=5/9*(u-32)
print ("Hier ist das Ergebnis",round(celsius,4))
# wann wir vergleichen wir nutzen immer doppel gleich 3==3
# true- false (bool)
if celsius>30:
    print("Es ist sehr heiß")
elif celsius<5:
    print("Es ist ein bisschen Kalt")
#elif is like if and elif but if with if is if or if 
else:
    print("sieht ganz gut aus :)")
#Only right codes here and the topics are nicely written on the website 