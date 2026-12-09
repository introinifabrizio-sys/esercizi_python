quanti=0
somma=0

for i in range (8):
    n=int (input("inserisci il numero"))
    if n>=10 and n<=50:
        quanti=quanti+1
        somma=somma+n

print (f"Quanti: {quanti}, somma: {somma}")
    
