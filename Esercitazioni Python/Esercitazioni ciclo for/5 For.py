somma = 0
 
for giorno in range (1,8):
    t= int (input("inserisci temperatura"))
    somma=somma+t
    if t>35:
        print ("ALLERTA: Caolore Estremo")
    elif t<0:
        print ("ATTENZIONE:Rischio Gelo")
    else:
        print ("Temperatura nella norma")

temperatura_media= somma/7
print (f"temperatura media {temperatura_media}") 


