utente_autenticato=True
ip_autorizzato=False
account_bloccato=False

if utente_autenticato and ip_autorizzato and not account_bloccato:
    print ("accesso consentito")
else:
    print("accesso negato")
