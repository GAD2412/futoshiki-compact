import os
file = open(*os.scandir('/input'))
rows = [[int(token) for token in next(file).split()] for start in range(int(next(file)))]
exec(f"""def main():
 for row in rows:
  for start in range(len(rows)):
   if not row[start]:
    for row[start] in sorted(set(range(len(rows) + 1)) - set(row[start] for row in rows) - set(row)):{'0>-rows[%s-1][%s-1]%s-rows[%s-1][%s-1] < 0 or '*int(next(file))%(*''.join(file).split(), )}main()
    row[start] = 0
    return 0
 for row in rows:
  print(*row, file = open('out'.join(file.name.split('in')), 'a'))
 exit()
main()""")