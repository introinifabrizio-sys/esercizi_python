sufficienti=0
somma_media=0


for i in range (6):
    v= float (input("inserisci il voto"))
    somma_media=somma_media +v
    if v>=18 and v<=30:
               sufficienti=sufficienti+1
              

media= somma_media/6

print (f"sufficienti {sufficienti}, media: {media}")


    
