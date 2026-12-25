import os
file = open(next(os.scandir('/input')))
rows = [[int(row) for row in sorted(next(file).split('>')) for row in row.split('<') for row in row.split()] for start in range(int(next(file)))]
s = [[int(row) - 1 for row in sorted(next(file).split('>')) for row in row.split('<') for row in row.split()] for start in range(int(next(file)))]
def main():
 for i, j, key, value in s:
  if rows[i][j]> rows[key][value] > 0: return 0
 for row in rows:
  for start in range(len(rows)):
   if not row[start]:
    for row[start] in sorted(set(range(len(row) + 1)) - set(row) - set(row[start] for row in rows)): main()
    row[start] = 0
    return 0
 for row in rows:
  print(*row, file = open('out'.join(file.name.split('in')), 'a'))
 exit()
main()