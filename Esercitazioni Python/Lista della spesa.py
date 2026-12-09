spesa=[]

while True:
    lista=input("Inserisci articolo o fine per uscire: ").lower()
    if lista != "fine":
        spesa.append (lista)
    else:
        break


print ()
print (f"Hai inserito {len(spesa)} articoli.")
print (f"Articoli nel carrello : {spesa}")
print (f"Il primo e l'ultimo articolo sono : {spesa[0]},spesa{[-1]}")
