import chess

board = chess.Board()

print(board)
turn = 0

while not board.is_checkmate():
    move_temp = ""
    if turn %2 == 0:
        while board.parse_san(move_temp) not in board.legal_moves:
            print("White turn, enter move:")
            move_temp = input()
    else:
            while move_temp not in board.legal_moves:
                print("Black turn, enter move:")
                move_temp = input()
    board.push_san(move_temp)
    print(board)

