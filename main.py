import os
line = open(*os.scandir('/input'))
rows = [[int(token) for token in next(line).split()] for start in range(int(next(line)))]
exec(f"""def solve():
 for row in rows:
  for start in range(len(rows)):
   if not row[start]:
    for row[start] in sorted(set(range(len(rows) + 1)) - set(row[start] for row in rows) - set(row)):{'0>-rows[%s-1][%s-1]%s-rows[%s-1][%s-1] < 0 or '* int(next(line))%(*line.read().split(), )}solve()
    row[start] = 0
    return 0
 for row in rows:print(* row, file = open('out'.join(line.name.split('in')), 'a'))
 exit()
solve()""")