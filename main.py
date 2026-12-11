import os
import bisect
a=os.environ.get('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(a)[0]
d=map(int,open(a+'/'+f).read().split())
o=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in range(next(d)):
 s=[]
 for _ in range(next(d)):j=bisect.bisect_left(s,x:=next(d));s[j:j+1]=x,
 print(len(s),file=o)
