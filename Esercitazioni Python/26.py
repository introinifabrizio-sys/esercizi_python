gelo=0
caldo_estremo=0

for giorni in range (7):
    temperatura= int (input(" inserisci la temperatura"))
    if temperatura >30:
        caldo_estremo= caldo_estremo +1
    elif temperatura<=0:
        gelo =gelo+1

print (f"gelo {gelo}, caldo estremo {caldo_estremo}")
    
