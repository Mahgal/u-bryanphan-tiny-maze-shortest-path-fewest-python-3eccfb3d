import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];L=open(I+'/'+f).read().splitlines();p=1;a=[]
for _ in range(int(L[0])):
 R,C=map(int,L[p].split());p+=1;g=L[p:p+R];p+=R
 s=[(x,y)for x in range(R)for y in range(C)if g[x][y]=='S'][0]
 d={s:0};q=[s]
 for x,y in q:
  for u,v in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
   if 0<=u<R and 0<=v<C and g[u][v]!='#'and(u,v)not in d:d[u,v]=d[x,y]+1;q+=[(u,v)]
 a+=str(min([d[x,y]for x in range(R)for y in range(C)if g[x][y]=='E'and(x,y)in d]or[-1])),
os.makedirs(O,exist_ok=1);open(O+'/'+f[:-3]+'.out','w').write('\n'.join(a)+'\n')
