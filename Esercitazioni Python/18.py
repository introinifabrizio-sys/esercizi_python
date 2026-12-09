totale_caratteri=0
Lunghe=0


for i in range (6):
    parole= input ("inserisci una parola:")
    totale_caratteri= totale_caratteri + len(parole)
    if len (parole) >5:
        Lunghe=Lunghe+1
       


media= int(totale_caratteri/6)

print (f"Totale caratteri: {totale_caratteri} | Lunghe: {Lunghe} | Media {media}")
