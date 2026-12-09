quanti=0
somma=0

for i in range (8):
    n=int (input("inserisci un numero:"))
    if n <20 or n>60:
        quanti=quanti+1
        somma=somma+n

print (f"quanti: {quanti}, somma: {somma}")
    
    
