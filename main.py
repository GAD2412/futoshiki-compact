import glob
row, = glob.glob('/input/*')
line = open(row).read().split()
s = int(line.pop(0))
lines = [int(line.pop(0)) for start in range(s*s)]
exec(f"""def read_input(start):
 for lines[start] in set(range(s+ 1))-set(lines[start-start%s:][:s]+lines[start%s: :s]):{'0>-lines[~s+%s*s+%s]%s-lines[~s+%s*s+%s] < 0 or '*int(line.pop(0))%(*line, )}read_input(lines.index(0))
 lines[start] = 0""")
try: read_input(lines.index(0))
except :print(*lines, file = open('out'.join(row.split('in')), 'w'))