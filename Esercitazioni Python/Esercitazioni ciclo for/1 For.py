n = int (input( "inserisci un numero"))
positivi=0
negativi=0
neutri=0

for i in range (0,n):
         x=int (input( "inserisci numero"))
         if x>0: 
             positivi=positivi+1
         elif x<0:
              negativi=negativi+1
         elif x==0:
             neutri=neutri+1
print (f"positivi:, {positivi}, negativi: {negativi}, neutri:, {neutri}")
        
         
        
         
