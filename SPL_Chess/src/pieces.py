import utils

class Move:
    def __init__(self, piece, start_pos, end_pos, target_piece):
        self.piece = piece
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.target_piece = target_piece

class ChessPiece:
    def __init__(self, color, rank, file, board):
        '''Initialize a chess piece

        Arguments:
        color -- the color of the player that owns the piece
        rank -- the rank/row the piece sits at
        file -- the file/column the piece sits at
        board -- refference to the ChessBoard object
        '''
        self.color = color
        self.rank = rank
        self.file = file
        self.board = board

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        pass

class Pawn(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'P'

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        direction = 1 if self.color == 0 else -1
        start_rank = 2 if self.color == 0 else 7
        next_rank = self.rank + direction
        if 1 <= next_rank <= 8:
            if self.board[next_rank, self.file] is None:
                moves.append(Move(self, (self.rank, self.file), (next_rank, self.file), None))
                two_rank = self.rank + 2 * direction
                if self.rank == start_rank and self.board[two_rank, self.file] is None:
                    moves.append(Move(self, (self.rank, self.file), (two_rank, self.file), None))
            if self.file - 1 >= 1:
                target = self.board[next_rank, self.file - 1]
                if target is not None and target.color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (next_rank, self.file - 1), target))
            if self.file + 1 <= 8:
                target = self.board[next_rank, self.file + 1]
                if target is not None and target.color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (next_rank, self.file + 1), target))
        return moves
            
class Rook(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'R'

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        for i in range(1, 8):
            if self.rank + i <= 8:
                if self.board[self.rank+i , self.file] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file), None))
                elif self.board[self.rank+i, self.file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file), self.board[self.rank+i, self.file]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1:
                if self.board[self.rank-i , self.file] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file), None))
                elif self.board[self.rank-i, self.file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file), self.board[self.rank-i, self.file]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.file + i <= 8:
                if self.board[self.rank, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file+i), None))
                elif self.board[self.rank, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file+i), self.board[self.rank, self.file+i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.file - i >= 1:
                if self.board[self.rank, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file-i), None))
                elif self.board[self.rank, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file-i), self.board[self.rank, self.file-i]))
                    break
                else:
                    break
            else:
                break
        return moves


class Knight(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'N'
        self.knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        for move in self.knight_moves:
            new_rank = self.rank + move[0]
            new_file = self.file + move[1]
            if 1 <= new_rank <= 8 and 1 <= new_file <= 8:
                if self.board[new_rank, new_file] == None:
                    moves.append(Move(self, (self.rank, self.file), (new_rank, new_file), None))
                elif self.board[new_rank, new_file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (new_rank, new_file), self.board[new_rank, new_file]))
        return moves

class Bishop(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'B'

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        for i in range(1, 8):
            if self.rank + i <= 8 and self.file + i <= 8:
                if self.board[self.rank+i, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file+i), None))
                elif self.board[self.rank+i, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file+i), self.board[self.rank+i, self.file+i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1 and self.file - i >= 1:
                if self.board[self.rank-i, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file-i), None))
                elif self.board[self.rank-i, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file-i), self.board[self.rank-i, self.file-i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank + i <= 8 and self.file - i >= 1:
                if self.board[self.rank+i, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file-i), None))
                elif self.board[self.rank+i, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file-i), self.board[self.rank+i, self.file-i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1 and self.file + i <= 8:
                if self.board[self.rank-i, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file+i), None))
                elif self.board[self.rank-i, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file+i), self.board[self.rank-i, self.file+i]))
                    break
                else:
                    break
            else:
                break
        return moves

class Queen(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'Q'

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        for i in range(1, 8):
            if self.rank + i <= 8 and self.file + i <= 8:
                if self.board[self.rank+i, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file+i), None))
                elif self.board[self.rank+i, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file+i), self.board[self.rank+i, self.file+i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1 and self.file - i >= 1:
                if self.board[self.rank-i, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file-i), None))
                elif self.board[self.rank-i, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file-i), self.board[self.rank-i, self.file-i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank + i <= 8 and self.file - i >= 1:
                if self.board[self.rank+i, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file-i), None))
                elif self.board[self.rank+i, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file-i), self.board[self.rank+i, self.file-i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1 and self.file + i <= 8:
                if self.board[self.rank-i, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file+i), None))
                elif self.board[self.rank-i, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file+i), self.board[self.rank-i, self.file+i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank + i <= 8:
                if self.board[self.rank+i, self.file] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file), None))
                elif self.board[self.rank+i, self.file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank+i, self.file), self.board[self.rank+i, self.file]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.rank - i >= 1:
                if self.board[self.rank-i, self.file] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file), None))
                elif self.board[self.rank-i, self.file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank-i, self.file), self.board[self.rank-i, self.file]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.file + i <= 8:
                if self.board[self.rank, self.file+i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file+i), None))
                elif self.board[self.rank, self.file+i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file+i), self.board[self.rank, self.file+i]))
                    break
                else:
                    break
            else:
                break
        for i in range(1, 8):
            if self.file - i >= 1:
                if self.board[self.rank, self.file-i] == None:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file-i), None))
                elif self.board[self.rank, self.file-i].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (self.rank, self.file-i), self.board[self.rank, self.file-i]))
                    break
                else:
                    break
            else:
                break
        return moves

class King(ChessPiece):
    def __init__(self, color, rank, file, board):
        super().__init__(color, rank, file, board)
        self.name = 'K'
        self.king_moves = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]

    def get_moves(self):
        '''Return a list of legal moves as Move objects'''
        moves = []
        for move in self.king_moves:
            new_rank = self.rank + move[0]
            new_file = self.file + move[1]
            if 1 <= new_rank <= 8 and 1 <= new_file <= 8:
                if self.board[new_rank, new_file] == None:
                    moves.append(Move(self, (self.rank, self.file), (new_rank, new_file), None))
                elif self.board[new_rank, new_file].color != self.color:
                    moves.append(Move(self, (self.rank, self.file), (new_rank, new_file), self.board[new_rank, new_file]))
        return moves