def teilbar(zahl,teiler):
    ist_teilbar = zahl % teiler == 0 
    #print(zahl, "ist durch", teilbar, end='')
    #if ist_teilbar:
     #   print("teilbar")
    #else:
     #   print("nicht teilbar")
    return ist_teilbar

def ist_prim(zahl):
    prim= True 
    for teiler in range(2,int(zahl**5)+1):
        if teilbar(zahl,teiler):
            prim=False 
            break 
    return prim
print(ist_prim(7920)) 