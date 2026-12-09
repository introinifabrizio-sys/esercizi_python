totale_spesa= input ("inserisci il totale")
totale_spesa= int (totale_spesa)
sconto_totale= totale_spesa *0.9
sconto_totale = int(sconto_totale)


if totale_spesa>50:
    print (sconto_totale)
else:
    print (totale_spesa,"sconto non previsto")
    
