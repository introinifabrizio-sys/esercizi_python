#Chiede all'utente un voto con input().
#Stampa il giudizio in base alla fascia:
#voto non valido (negativo o sopra 30): "Voto non valido"
#da 0 a 17: "Insufficiente"
#da 18 a 23: "Sufficiente"
#da 24 a 27: "Buono"
#da 28 a 30: "Ottimo"






voto= input ("inserisci il voto")
voto= int (voto)

if voto <0 or voto >30:
    print ("Voto non valido")
elif voto <=17:
    print ("Voto insufficiente")
elif voto<=23:
    print ("Sufficiente")
elif voto <=27:
    print ("buono")
elif voto <=30:
    print ("ottimo")
    
