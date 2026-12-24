import glob
line, = glob.glob('/input/*')
s,*rows = open(line).read().split()
s = int(s)
*number, n = map(int, rows[:s*s+ 1])
exec(f"""def main():
 key = number.index(0)
 for number[key] in set(range(s+ 1))-set(number[key%s: :s]+ number[key-key%s:][:s]):{'0<number[~s+%s+%s*s]%s number[~s+%s+%s*s] > 0 or '*n%(*rows[:s*s: - 1],)}main()
 number[key] = 0""")
try: main()
except :print(*number, file = open('out'.join(line.split('in')),'w'))