from enum import Enum

WINNING_COMBINATIONS = [
   [[0, 0], [0, 1], [0, 2]],
   [[1, 0], [1, 1], [1, 2]],
   [[2, 0], [2, 1], [2, 2]],
   [[0, 0], [1, 0], [2, 0]],
   [[0, 1], [1, 1], [2, 1]],
   [[0, 2], [1, 2], [2, 2]],
   [[0, 0], [1, 1], [2, 2]],
   [[0, 2], [1, 1], [2, 0]]
]

class Status(Enum):
    PLAYING = "playing"
    WON = "won"
    DRAW = "draw"

class Symbol(Enum):
    X = "x"
    O = "o"

class Player:
    def __init__(self, name, symbol: Symbol):
        self.name = name
        self.symbol = symbol

    


class TicTacToe:
    def __init__(self, player1: Player, player2: Player):
        self.board = [
           [ None, None, None],
           [ None, None, None],
           [ None, None, None]             
        ]
        self.player1 = player1
        self.player2 = player2
        self.turn = self.player1
        self.status = Status.PLAYING
        self.winner = None
            
    def move(self, x, y):
        if self.status != Status.PLAYING:
            return False
            
        if self.board[x][y] is not None:
            #self.display_message("Choose an empty cell")
            return False
        else:
            self.board[x][y] = self.turn.symbol
            self.update_status()
            return True

    def switch_turn(self):      
        if self.turn == self.player1:
            self.turn = self.player2
        else:
            self.turn = self.player1

    def update_status(self):
        if self.check_winner(self.turn):
            self.status = Status.WON
            self.winner = self.turn         
        elif not any(None in row for row in self.board):
            self.status = Status.DRAW    
        else:
            self.switch_turn()
    
    def check_winner(self, player: Player):
        symbol = player.symbol
        for combination in WINNING_COMBINATIONS:
            if all(self.board[row][col] == symbol for row, col in combination):
                return True
        return False


    
    #def display_message(self, message: str):
        #some how make pygame display a message
