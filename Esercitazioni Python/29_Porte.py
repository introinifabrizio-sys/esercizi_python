well_known=0 
registered=0 
dynamic=0
non_valide=0

for i in range (6):
    porta= int (input("inserisci la porta"))

    if porta<=1023 and porta >=0:
        well_known=well_known +1
    elif porta>=1024 and porta<= 49151: 
        registered=registered+1
    elif porta>=49152 and porta<=65535:
        dynamic=dynamic+1
    else:
        non_valide=non_valide+1

print (f" well_known {well_known} | registered {registered} | dynamyc {dynamic} | non valide {non_valide}")
