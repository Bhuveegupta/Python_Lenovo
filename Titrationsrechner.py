c1= float(input("Bitte geben Sie den Wert bekannter Konzentration(Titrant)ein:"))
v1= float(input("Bitte geben Sie den Wert bekannter Volume(Titrant):"))
v2= float(input("Bitte geben Sie den Wert unbekannten Volume Lösung:"))
c2= (c1*v1)/v2
print("Den Wert von unbekannten Lösung ist:",round(c2,2))