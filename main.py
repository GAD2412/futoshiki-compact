import glob
n,=glob.glob('/input/*')
r,*e=open(n).read().split()
r=int(r)
*s,f=map(int,e[:r*r+1])
exec(f"""def x():
 a=s.index(0)
 for s[a] in set(range(r+1))-set(s[a%r::r]+s[a-a%r:][:r]):{'0<s[~r+%s+%s*r]%ss[~r+%s+%s*r]>0 or '*f%(*e[:r*r:-1],)}x()
 s[a]=0""")
try:x()
except:print(*s,file=open('out'.join(n.split('in')),'w'))