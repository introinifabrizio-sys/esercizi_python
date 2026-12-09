#Esercizio 1: Somma dei numeri inseriti (solo accumulatore)

#Chiedi quanti numeri vuole inserire l'utente. Con un ciclo for, leggi i numeri uno alla volta e stampa la loro somma alla fine.

#Esempio con N = 3 e valori 4, 6, 10 → Somma: 20

n= int (input("inserisci quanti numeri vuoi inserire"))
somma=0

for i in range (0,n):
    numero=int (input("inserisci un numero"))
    somma= somma+numero
    print (i)

print (somma)
    
