# 4 Indovina il numero

numero_segreto=7
indovinato=False

while not indovinato:
    numero=int(input("inserisci il numero segreto"))
    if numero==numero_segreto:
        indovinato=True

print (f" {numero_segreto} Indovinato il numero segreto")
