totale = 0

for i in range(5):
    prezzo = float(input("Inserisci il prezzo: "))
    totale = totale + prezzo

if totale < 50:
    sconto = 0
elif totale < 100:
    sconto = 5
else:
    sconto = 10

da_pagare = totale - totale * sconto / 100

print(f"Totale: {totale} | Sconto: {sconto}% | Da pagare: {da_pagare}")
