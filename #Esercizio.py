#Esercizio

import json 

try:
    with open("rubrica.json", "r") as c:
        rubrica = json.load(c)
except FileNotFoundError:
    rubrica = []

id=len(rubrica)
categoria = ("lavoro", "amici","famiglia")
   

def aggiungi_contatto (nome,numero, mail, scelta_categoria):
    global id
    id=id+1
    contatti ={"nome":nome,"numero":numero, "mail": mail, "id":id, "categoria": scelta_categoria}
    return contatti


def cerca_contatto (rubrica, id_contatto):
    trovato = False
    for i in (rubrica):
        if id_contatto == i["id"]:
            print (i)
            trovato =True
    if trovato == False:
        print ("Contatto non trovato")


def elimina_contatto (rubrica, id_contatto):
    trovato=False
    for e in (rubrica):
        if id_contatto == e["id"]:
            rubrica.remove(e)
            trovato=True
    if trovato==False:
        print ("Contatto non trovato e non eliminato")

def salva_rubrica():
         with open("rubrica.json", "w") as c:
                     json.dump(rubrica, c)


while True:
    print ("Digita 1 per aggiungi_contatto")
    print ("Digita 2 per cerca_contatto")
    print ("Digita 3 per elimina_contatto")
    print ("Digita 4 per uscire\n")
    scelta = int(input( "Inserisci il numero della scelta: "))
    if scelta == 1:
        nome =input ("Inserisci il nome: ")
        numero = input ("inserisci il numero di telefono: ")
        email= input ( "inserisci email: ")
        scelta_categoria = input ("inserisci categoria: ")
        nuovo_contatto= aggiungi_contatto (nome, numero, email, scelta_categoria)
        rubrica.append(nuovo_contatto)
        salva_rubrica()
    if scelta == 2:
         id_contatto =int(input("inserisci id contatto:"))
         cerca_contatto(rubrica, id_contatto)
    if scelta == 3:
         contatto_da_eliminare = int(input ("Inserisci il contatto da eliminare:"))
         elimina_contatto (rubrica, contatto_da_eliminare)
         salva_rubrica()
    if scelta == 4:
         break
     
