import glob,bisect
p=glob.glob('/input/*')[0]
s=map(int,open(p).read().split())
f=open(p.replace('in','out'),'w')
for _ in[0]*next(s):
 a=[]
 for _ in[0]*next(s):
  x=next(s);j=bisect.bisect_left(a,x);a[j:j+1]=[x]
 print(len(a),file=f)
