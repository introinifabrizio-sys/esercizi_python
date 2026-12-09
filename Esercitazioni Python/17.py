firma_nota=False
comportamento_sospetto=True
firmato_digitalmente=False

if firma_nota==True:
    print ("bloccato")
elif comportamento_sospetto==True and firmato_digitalmente==False:
    print ("In quarantena")
elif comportamento_sospetto==True and firmato_digitalmente==True:
    print ("Da analizzare")
else:
    print ("Sicuro")
