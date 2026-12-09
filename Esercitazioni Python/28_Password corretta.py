password_corretta = str("Sicura2026")
p=0

while p<=2:
    password =str(input("inserisci la password:"))
    if password==password_corretta:
        print ("Accesso consentito")
        break
    elif password != password_corretta:
        p=p+1
        if p==3:
            print("Account bloccato")
    
