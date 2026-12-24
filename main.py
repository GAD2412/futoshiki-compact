import glob
line, = glob.glob('/input/*')
s,*rows = open(line).read().split()
s = int(s)
*number, file = map(int, rows[:s*s+ 1])
exec(f"""def fib(nxt):
 for number[nxt] in set(range(s+ 1))-set(number[nxt%s: :s]+number[nxt-nxt%s:][:s]):{'0>-number[%s*s+%s+~s]%s-number[%s*s+%s+~s] < 0 or '* file%(*rows[s*s+ 1:],)} fib(number.index(0))
 number[nxt] = 0""")
try: fib(number.index(0))
except :print(*number, file = open('out'.join(line.split('in')),'w'))