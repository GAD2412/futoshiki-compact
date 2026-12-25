import os
line = open(*os.scandir('/input'))
s = int(next(line))
lines = [int(token) for token in line.read(s*s*2).split()]
exec(f"""def solve(value):
 for lines[value] in set(range(s+ 1))^set(lines[value%s: :s]+lines[value-value%s:][:s]):{'0>-lines[~s+%s*s+%s]%s-lines[~s+%s*s+%s] < 0 or '* int(next(line))%(*line.read().split(), )} solve(lines.index(0))
 lines[value] = 0""")
try: solve(lines.index(0))
except :print(*lines, file = open('out'.join(line.name.split('in')), 'x'))