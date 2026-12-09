q= int (input("inserisci quantita"))

for i in range (0,q):
    n=int (input("numero"))
    if i==0:
        max=n
        min=n
    else:
        if n >max:
            max=n
        else:
            if n<min:
                min=n


            
print ("il maggiore è: ", max)
print ("il minore è:", min)
