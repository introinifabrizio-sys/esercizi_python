parola=""
vocali=0
consonanti=0

parola= input("Inserisci una parola: ").lower()
for i in parola:
    if i in "aeiou":
        vocali=vocali+1
    elif i.isalpha():
        consonanti=consonanti+1
        
            

print (f"vocali: {vocali}, consonanti {consonanti}, parola: {vocali+consonanti} ")
    
