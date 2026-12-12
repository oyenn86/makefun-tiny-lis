from glob import*
from bisect import*
for p in glob('/input/*.in'):
 t=[*map(int,open(p).read().split())];i=1;o=[]
 while i<len(t):
  n=t[i];d=[]
  for x in t[i+1:i+1+n]:
   j=bisect_left(d,x);d[j:j+1]=x,
  i+=n+1;o+=str(len(d)),
 open('/output/'+p[7:-3]+'.out','w').write('\n'.join(o))
