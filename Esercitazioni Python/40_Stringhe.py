#2
while True:
    prezzi={
    "A1": 1.50,
    "A2": 1.80, 
    "B1": 1.20, 
    "B2": 1.00, 
    "C1": 0.80 
    }
    
    menu = ["A1 Patatine 1.50$",
            "A2 Cioccolata 1.80$",
            "B1 Biscotti 1.20$",
            "B2 Succo 1.00$",
            "C1 Acqua 0.80$",
    ]

    Codice=""
    totale=0
    accumulo=0
    prodotti=""

    
    print ("-" *23)
    print ("DISTRIBUTORE AUTOMATICO")
    print ("-" *23)
    print ()
    for riga in menu:
        print (riga)
    while True:    
        codice= input("Inserisci codice o (FINE per terminare):").upper()
        if codice.lower() == "fine":
            print()
            print (f"Totale da pagare {totale} $")
            print ()
            print (f"Numero prodotti: {accumulo}")
            print()
            print (f"Prodotti selezionati: {prodotti.rstrip('-')}")
            break


        if codice in prezzi:
            totale=totale+prezzi[codice]
            accumulo=accumulo+1
            prodotti=prodotti + codice +"-"
