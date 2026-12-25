import os
file = open(next(os.scandir('/input')))
rows, lines = [[[int(row) - value for row in sorted(next(file).split('>')) for row in row.split('<') for row in row.split()] for start in range(int(next(file)))] for value in range(2)]

def main():
 for i, j, key, value in lines:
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