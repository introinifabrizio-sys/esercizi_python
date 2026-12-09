#indovina la parola
password = "Ciao.123!"
contatore= 3
parola= ""

for i in range(4,1,-1):
    parola=input("inserisci la password:")
    if parola!=password:
        contatore=contatore-1
        print (f"Sbagliata. Tentativi rimasti: {contatore}")
    elif parola ==password:
        print ("accesso consentito")
        break
else:
    print ("accesso bloccato")
