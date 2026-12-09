n=int(input("Fino a che numero vuoi conoscere i primi: "))
p="2"
for i in range(3,n+1):
    prime=False
    for j in range(i-1,1,-1):
        if i%j == 0:
            prime=True
            break
    if prime==False:
        p=p+"-"+str(i)
print(p)
      
