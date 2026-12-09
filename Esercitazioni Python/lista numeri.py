numeri=[]


while True:
    insert=int(input("inserisci un numero o 0 per uscire:"))
    if insert==0:
        break
    elif insert !=0:
        numeri.append(insert)

for i in numeri:  
    if i%2==0:
        print (f"numero pari: {i}")
