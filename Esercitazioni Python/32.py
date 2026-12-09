#Chiede all'utente l'importo della spesa con input() (anche con decimali, quindi usa float()).
#Stampa lo sconto applicato in base all'importo:
#importo negativo: "Importo non valido"
#sotto 50 euro: "Nessuno sconto"
#da 50 a 99.99 euro: "Sconto 5%"
#da 100 a 199.99 euro: "Sconto 10%"
#200 euro e oltre: "Sconto 20%"

importo_spesa= input (" Inserisci l'importo della spesa")
importo_spesa= float (importo_spesa)

if importo_spesa<0:
    print ("Importo non valido")
elif importo_spesa<50:
    print ("Nessuno sconto")
elif importo_spesa<100:
    print ("Sconto 5%")
elif importo_spesa<200:
    print ("Sconto 10%")
else:
    print ("Sconto 20%")
