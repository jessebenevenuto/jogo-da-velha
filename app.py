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
  if board[row][column] != ' ':
    print()
    print("⛔ Jogada inválida! Essa posição já foi ocupada, escolha outra jogada e tente novamente.")
    return player

  board[row][column] = player
  return 'o' if player == 'x' else 'x'

while True:
  print()
  row = int(input(f'[Player {player}] - Escolha sua linha [0|1|2]: '))
  column = int(input(f'[Player {player}] - Escolha sua coluna [0|1|2]: '))
  player = toPlay(row, column)
  print()
  displayBoard()
