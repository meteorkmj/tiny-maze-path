import os
n=os.listdir('/input')[0]
t=open('/input/'+n).read().splitlines()
k=1
r=list()
for _ in[0]*int(t[0]):
 h,w=map(int,t[k].split());g=''.join(t[k+1:k+h+1]);k+=h+1
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in[x-1,x+1,x-w,x+w]:
   if-1<y<len(g)and g[y]!='#'and y not in d and abs(y%w-x%w)+abs(y//w-x//w)<2:d[y]=d[x]+1;q+=[y]
 r+=[str(d.get(g.index('E'),-1))]
os.makedirs('/output',exist_ok=1)
open('/output/'+n[:-3]+'.out','w').write('\n'.join(r)+'\n')
