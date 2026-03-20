rec = [0]
for i in range(1,100):
    ziel= rec[-1]-i 
    if ziel>0 and ziel not in rec:
        rec.append(ziel)
    else: 
        rec.append(rec[-1]+i)
print(rec)

