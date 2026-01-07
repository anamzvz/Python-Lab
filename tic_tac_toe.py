board = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]

from random import randrange
    
def display_board(board):
    separacion = "+-------+-------+-------+"
    huecos = "|       |       |       |"
    for row in range(3):
        print(separacion)
        print(huecos)
        print("|   " + str(board[row][0]) + "   |   " + str(board[row][1]) + "   |   " + str(board[row][2]) + "   |")
        print(huecos)
    print(separacion)

def enter_move(board):
    while True:
        try:
            move = int(input("Ingresa tu movimiento:"))
            if move < 1 or move > 9:
                print("Escoge un número del 1 al 9.")
                continue
            move = move - 1
            row = move // 3
            column = move % 3
            casilla = board[row][column]
            if casilla == 'O' or casilla == 'X':
                print("Casilla ocupada. Escoja otra.")
                continue
            board[row][column] = 'O'
            break
        except ValueError:
            print("Entrada inválida. Vuelva a intentarlo.")
            continue
        
        print(board)
        enter_move(board)
        
def make_list_of_free_fields(board):
    free_fields = []
    for row in range(3):
        for column in range(3):
            if board[row][column] == 'X' or board[row][column] == 'O':
                continue
            else:
                free_fields.append((row, column))
    return free_fields
                
def victory_for(board, sign):
    for i in range(3):
        if board[i][0] == sign and board[i][1] == sign and board[i][2] == sign:
            return True
        elif board[0][i] == sign and board[1][i] == sign and board[2][i] == sign:
            return True
    if board[0][0] == sign and board[1][1] == sign and board [2][2] == sign:
            return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
            return True
    return False

from random import randrange
def draw_move(board):
    libres = make_list_of_free_fields(board)
    if len(libres) == 0:
        return
    azar = randrange(len(libres))
    coordenadas_elegidas = libres[azar]
    row, column = coordenadas_elegidas
    board[row][column] = 'X'

#JUEGO

board[1][1] = 'X'

while True:
    display_board(board)
    enter_move(board)
    draw_move(board)
    if victory_for(board, 'O'):
        display_board(board)
        print("Enhorabuena, has ganado.")
        break
    elif len(make_list_of_free_fields(board)) == 0:
        display_board(board)
        print("¡EMPATE!")
        break
    if victory_for(board, 'X'):
        display_board(board)
        print("Has perdido.")
        break
    