q= int (input("inserisci quantita"))

for i in range (0,q):
    n=int (input("numero"))
    if i==0:
        max=n
    else:
        if n >max:
            max=n
print ("il maggiore è: ", max)
