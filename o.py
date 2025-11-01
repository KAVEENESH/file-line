r=open('tank.txt','r')
counter=0
c=r.read()
colist=c.split('\n')
print (colist)
counter=len(colist)
print(f"no. of file lines in this is:{counter}")