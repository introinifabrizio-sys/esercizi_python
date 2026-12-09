maggiorenni=0
minorenni=0
for i in range (0,6):
    eta= int (input("inserisci età"))
    if eta>=18:
        maggiorenni= maggiorenni+1
    else:
        minorenni=minorenni+1
print (f"maggiorenni: {maggiorenni}, minorenni {minorenni}")
              
