speciali=0
altri=0

for i in range (8):
    n= int (input("inserisci un numero"))
    if n%3==0 or n%5==0:
        speciali=speciali+n
    else:
        altri= altri+n

differenza = speciali -altri

print (f"Speciali: {speciali}, Altri: {altri}, Differenza: {differenza}")
