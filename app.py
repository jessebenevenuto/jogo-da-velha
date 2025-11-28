board = [
          [' ', ' ', ' '],
          [' ', ' ', ' '],
          [' ', ' ', ' '],
        ]

player = 'x'

def displayBoard():
  print('-'* 13)
  print('JOGO DA VELHA')
  print('-' * 13)
  for row in board:
    print(f'| {row[0]} | {row[1]} | {row[2]} |')
    print('-' * 13)
   
  print()

def toPlay(row, column):
  board[row][column] = player
  if player == 'x':
    return 'o'
  else:
    return 'x'

player = toPlay(0,0)
player = toPlay(1,1)


displayBoard()
