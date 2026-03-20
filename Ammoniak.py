# != ungleich, >= größer gleich, <=kleiner gleich, 
# // ganzzahlige division (5//2= 2), % gibt rest (divisible by 2?)
temp= float(input("Bitte geben Sie die aktuelle Temperatur in Grad von Ammoniak:"))
if temp>-77.7:
    print("Aggregatzustand von Ammoniak ist flüssig")
elif temp>-33: 
    print("Aggregatzustand von Ammoniak ist gasförmig")
else:
    print("Aggregatzustand von Ammoniak ist Fest")

