fib= [1,1]
for _ in range(98):
    nächste= fib[-1]+fib[-2]
    fib.append(nächste)
print(fib[99])
