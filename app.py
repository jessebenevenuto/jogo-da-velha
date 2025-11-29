import os

# Exemplo resumido da criação de um tabuleiro:
# tabuleiro = [ ['' for _ in range(3)] for _ in range(3)]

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
  if row < 0 or row > 2:
    print()
    print('⛔ Jogada inválida! Apenas os seguintes números inteiros [0|1|2] são suportados.')
    return player

  # Expressão abaixo é uma alternativa a expressão acima. Possui exatamente a mesma função.
  if not 0 <= column <= 2:
    print()
    print('⛔ Jogada inválida! Apenas os seguintes números inteiros [0|1|2] são suportados.')
    return player

  if board[row][column] != ' ':
    print()
    print('⛔ Jogada inválida! Essa posição já foi ocupada, escolha outra jogada e tente novamente.')
    return player

  board[row][column] = player
  return 'o' if player == 'x' else 'x'

def hasChampion():
  for row in range(3):
    if (board[row][0] != ' ' and
        board[row][0] == board[row][1] and
        board[row][0] == board[row][2]
    ):
      print(f'[Player {board[row][0]}] - É O CAMPEÃO! 🎉')
      print()
      return True
      
  for column in range(3):
    if (board[0][column] != ' ' and
        board[0][column] == board[1][column] and
        board[0][column] == board[2][column]
    ):
      print(f'[Player {board[0][column]}] - É O CAMPEÃO! 🎉')
      print()
      return True

  if (
      board[1][1] != ' ' and 
      (
        (
          board[0][0] == board[1][1] and
          board[0][0] == board[2][2]
        ) or (
          board[2][0] == board[1][1] and
          board[2][0] == board[0][2]
        )
      )
  ):
    print(f'[Player {board[1][1]}] - É O CAMPEÃO! 🎉')
    print()
    return True

  return False

def hasOld():
  for row in range(3):
    for column in range(3):
      if board[row][column] == ' ':
        return False
  print('[👵] - DEU VELHA!')
  print()
  
  return True

while True:
  print()
  try:
    row = int(input(f'[Player {player}] - Escolha sua linha [0|1|2]: '))
    column = int(input(f'[Player {player}] - Escolha sua coluna [0|1|2]: '))
    player = toPlay(row, column)
  except IndexError:
    print()
    print('⛔ Jogada inválida! O local que você está tentando acessar não existe no tabuleiro. Escolha uma das posições a seguir [0|1|2] e tente novamente.')
  except ValueError:
    print()
    print('⛔ Jogada inválida! Apenas os seguintes números inteiros [0|1|2] são suportados.')

  os.system('clear')
  displayBoard()
  
  if hasChampion() or hasOld():
    break