import glob
a,=glob.glob('/input/*')
s,*n=open(a).read().split()
s=int(s)
*o,=map(int,n[:s*s])
exec(f"""def x():
 y=o.index(0)
 for o[y] in set(range(s+1))-set(o[y%s::s]+o[y-y%s:][:s]):{'0<o[~s+%s+%s*s]%so[~s+%s+%s*s]>0 or '*int(n[s*s])%(*n[:s*s:-1],)}x()
 o[y]=0""")
try:x()
except:print(*o,file=open('out'.join(a.split('in')),'w'))