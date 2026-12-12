from glob import*
from bisect import*
f=glob('/input/*')[0]
o=""
for l in open(f).readlines()[2::2]:
 d=[]
 for x in map(int,l.split()):
  j=bisect_left(d,x);d[j:j+1]=x,
 o+=f'{len(d)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
