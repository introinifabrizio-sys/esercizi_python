#1
while True:
    parola_segreta=""
    lettera=""
    contrario=""
    contatore=0
    parola=""

    while len(parola_segreta)<5:
        parola_segreta=input("Inserisci la parola segreta: ")
        print()
    else:
        print("Analizza la parola segreta")
        print()
        for i, lettera in enumerate (parola_segreta, start=1):
            print (f"Carattere {i}: {lettera}")
        print()
        print (f"Parola originale: {parola_segreta.upper()}")
    for e in parola_segreta[::-1]:
        contrario=contrario + e

    print (f"Parola al contrario: {contrario}")

    for lettera in parola_segreta:
        if lettera.lower()== "a":
            contatore=contatore+1

    print (f"La lettera A compare {contatore} volte")
    
    if parola_segreta==contrario:

        print ("Attenzione: parola palindroma!")
    print()
    risposta=input(" Vuoi analizzare un altra parola?")
    if risposta.lower()== "n":
        break
