from enum import Enum
from typing import TypeAlias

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

class Symbol(Enum):
    X = "x"
    O = "o"

State: TypeAlias = list[list[Symbol | None]]
Action: TypeAlias = tuple[int, int]

#returns the S0 of the board (empty board)
def initial_state() -> State:
    return [
           [ None, None, None],
           [ None, None, None],
           [ None, None, None]             
        ]

#returns which player has next turn, given a state
def player(state: State) -> Symbol:
    x = 0
    o = 0
    for row in state:
        for cell in row:
            if cell == Symbol.X:
                x += 1
            elif cell == Symbol.O:
                o += 1
    if x > o:
        return Symbol.O
    else:
        return Symbol.X

#returns all possible actions available in the current state
def actions(state: State) -> set[Action]:
    possible_actions = set()
    for row_index, row in enumerate(state):
        for col_index, cell in enumerate(row):
            if cell is None:
                possible_actions.add((row_index, col_index))
    return possible_actions

# returns the state that results from taking a given action in the current state
def result(state: State, action: Action) -> State:
    if terminal(state):
        raise ValueError("game is over")
    if (action[0], action[1]) not in actions(state):
        raise ValueError("invalid move")
    symbol = player(state)
    new_board = [row.copy() for row in state]    
    new_board[action[0]][action[1]] = symbol
    return new_board

#returns the winner of the game if theres one
def winner(state: State) -> Symbol | None:
    for symbol in Symbol:
        for combination in WINNING_COMBINATIONS:
            if all(state[row][col] == symbol for row, col in combination):
                return symbol
    return None

#returns whether the game is over (bool)
def terminal(state: State) -> bool:
    if winner(state):
        return True
    if not actions(state):
        return True
    return False

#func, returns numerical value of the game (1, 0, -1)
def utility(state: State) -> int:
    if not terminal(state):
        raise ValueError("game not over")

    util = winner(state)

    if util == Symbol.X:
        return 1
    elif util == Symbol.O:
        return -1
    else:
        return 0
    