accesso_consentito=False
password_corretta="Ciao"

while not accesso_consentito:
    password=input ("inserisci la password corretta")
    if password==password_corretta:
        accesso_consentito=True

print ("accesso consentito")
