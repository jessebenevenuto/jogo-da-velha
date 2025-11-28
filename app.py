board = [
          [' ', ' ', ' '],
          [' ', ' ', ' '],
          [' ', ' ', ' '],
        ]

def displayBoard():
  print()
  print('-' * 13)
  for line in board:
    print(f'| {line[0]} | {line[1]} | {line[2]} |')
    print('-' * 13)
   
  print()
  
displayBoard()