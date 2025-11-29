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
    print('⛔ Jogada inválida! Essa posição já foi ocupada, escolha outra jogada e tente novamente.')
    return player

  board[row][column] = player
  return 'o' if player == 'x' else 'x'

while True:
  print()
  try:
    row = int(input(f'[Player {player}] - Escolha sua linha [0|1|2]: '))
    column = int(input(f'[Player {player}] - Escolha sua coluna [0|1|2]: '))
    player = toPlay(row, column)
  except IndexError:
    print()
    print('⛔ Erro! O local que você está tentando acessar não existe no tabuleiro. Escolha uma das posições a seguir [0|1|2] e tente novamente.')
  except ValueError:
    print()
    print('⛔ Erro! Apenas os seguintes números inteiros [0|1|2] são suportados.')

  print()
  displayBoard()