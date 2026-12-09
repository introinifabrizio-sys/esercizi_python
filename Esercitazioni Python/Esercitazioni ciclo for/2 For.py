inizio= int(input("inserisci inizio"))
fine= int (input("inserisci fine"))

pari=0
dispari=0

for i in range(inizio,fine):
           if i%2==0:
               pari=pari+1
           else:
            dispari=dispari+1
print (f"dispari:, {dispari}, pari: {pari}")
if pari>dispari:
    print ("ci sono piu numeri pari")
elif dispari> pari:
    print (" ci sono piu numeri dispari")
else:
    dispari==pari
    print (" i numeri dispari e pari sono uguali")
           
           
