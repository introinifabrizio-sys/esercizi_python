trovato= False

for i in range (8):
    numero= int (input("inserisci il numero"))
    if numero<0:
        trovato= True

if trovato:
    print ("presente almeno un negativo")
else:
    print ("nessun negarivo trovato")
