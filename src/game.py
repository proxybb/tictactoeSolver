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

class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def play(self):
        move = #get the click input from pygame as 2 digits or smth else maybe
        return move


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

    def play_turn(self):
        if self.move(self.turn):
            self.update_status()

    def move(self, player: Player):
        move = player.play()

        if move is None:
            return

        if self.board[move[0]][move[1]] is not None:
            self.display_message("Choose an empty cell")
            return False
        else:
            self.board[move[0]][move[1]] = player.symbol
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


    
    def display_message(self, message: str):
        #some how make pygame display a message

    



