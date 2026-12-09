numero=0
in_esecuzione=False
somma=0

while not in_esecuzione:
    numero=int (input("inserisci un numero"))
    somma=numero+in_esecuzione
    if numero==str("fine"):
                in_esecuzione=True

print (somma)
