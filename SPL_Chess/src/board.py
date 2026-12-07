import pieces
import utils

class ChessBoard:
    '''Wrapper for an 8x8 matrix that represents a chessboard.

    Atributes:
    board -- 8x8 ChessPiece matrix
    move -- method that realizes a move on the board
    log_board -- method that prints the board matrix to the console
    '''
    def __init__(self):
        '''Initialize the chessboard with pieces in their starting positions.'''
        self.board = [
            [None], #These kind of None values are used to make the board 1-indexed
            [   
                None, #These kind of None values are used to make the board 1-indexed
                pieces.Rook(0, 1, 1, self),
                pieces.Knight(0, 1, 2, self),
                pieces.Bishop(0, 1, 3, self),
                pieces.Queen(0, 1, 4, self),
                pieces.King(0, 1, 5, self),
                pieces.Bishop(0, 1, 6, self),
                pieces.Knight(0, 1, 7, self),
                pieces.Rook(0, 1, 8, self)
            ],
            [
                None,
                pieces.Pawn(0, 2, 1, self),
                pieces.Pawn(0, 2, 2, self),
                pieces.Pawn(0, 2, 3, self),
                pieces.Pawn(0, 2, 4, self),
                pieces.Pawn(0, 2, 5, self),
                pieces.Pawn(0, 2, 6, self),
                pieces.Pawn(0, 2, 7, self),
                pieces.Pawn(0, 2, 8, self)
            ],
            [
                None,
                None, None, None, None, None, None, None, None
            ],
            [
                None,
                None, None, None, None, None, None, None, None
            ],
            [   
                None,
                None, None, None, None, None, None, None, None
            ],
            [
                None,
                None, None, None, None, None, None, None, None
            ],
            [
                None,
                pieces.Pawn(1, 7, 1, self),
                pieces.Pawn(1, 7, 2, self),
                pieces.Pawn(1, 7, 3, self),
                pieces.Pawn(1, 7, 4, self),
                pieces.Pawn(1, 7, 5, self),
                pieces.Pawn(1, 7, 6, self),
                pieces.Pawn(1, 7, 7, self),
                pieces.Pawn(1, 7, 8, self)
            ],
            [
                None,
                pieces.Rook(1, 8, 1, self),
                pieces.Knight(1, 8, 2, self),
                pieces.Bishop(1, 8, 3, self),
                pieces.Queen(1, 8, 4, self),
                pieces.King(1, 8, 5, self),
                pieces.Bishop(1, 8, 6, self),
                pieces.Knight(1, 8, 7, self),
                pieces.Rook(1, 8, 8, self)
            ]
        ]

    def __getitem__(self, pos):
        '''Return the piece at the given position on the board.

        Keyword arguments:
        pos -- A tuple (row, col) representing the position on the board.
        '''
        return self.board[pos[0]][pos[1]]

    def __setitem__(self, pos, piece):
        '''Set the piece at the given position on the board.

        Keyword arguments:
        pos -- A tuple (row, col) representing the position on the board.
        piece -- The piece to place at the given position.
        '''
        self.board[pos[0]][pos[1]] = piece

    def __delitem__(self, pos):
        '''Remove the piece at the given position on the board.

        Keyword arguments:
        pos -- A tuple (row, col) representing the position on the board.
        '''
        self.board[pos[0]][pos[1]] = None

    def get_all_moves(self, color):
        '''Return a list of all possible moves for the given color.
        '''
        moves = []
        for row in range(1, 9):
            for column in range(1, 9):
                piece = self.board[row][column]
                if piece is not None and piece.color == color:
                    temp_moves = piece.get_moves()
                    if temp_moves is not None:
                        moves.extend(temp_moves)
        return moves

    def move(self, move):
        '''Realize a move on the board.

        Keyword arguments:
        move -- A Move object that contains the information needed to perform the move.
        '''
        self.board[move.start_pos[0]][move.start_pos[1]] = None
        self.board[move.end_pos[0]][move.end_pos[1]] = move.piece
        move.piece.rank, move.piece.file = move.end_pos

    def log_board(self):
        for row in range (1, 9):
            row_str = ""
            for column in range (1, 9):
                piece = self.board[row][column]
                if piece is None:
                    row_str += "_ "
                else:
                    row_str += piece.name + " "
            print(row_str)
        print("\n")

    def log_all_moves(self, color):
        '''Print all possible moves a color can make.
        '''
        if(color == 0):
            print("White's possible moves:")
        else:
            print("Black's possible moves:")
        moves = self.get_all_moves(color)
        for move in moves:
            if(move.target_piece is not None):
                print(f"{move.piece.name}({utils.file_letters[move.start_pos[1]]}{move.start_pos[0]}) takes ({utils.file_letters[move.end_pos[1]]}{move.end_pos[0]})")
            else:
                print(f"{move.piece.name}({utils.file_letters[move.start_pos[1]]}{move.start_pos[0]}) to ({utils.file_letters[move.end_pos[1]]}{move.end_pos[0]})")
        print('\n')
