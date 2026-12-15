
import pytest

from game import TicTacToe, Player, Symbol, Status


@pytest.fixture
def game():
    player1 = Player("Player 1", Symbol.X)
    player2 = Player("Player 2", Symbol.O)
    return TicTacToe(player1, player2)


# Initial state


def test_game_starts_with_empty_board(game):
    assert game.board == [
        [None, None, None],
        [None, None, None],
        [None, None, None],
    ]


def test_game_starts_with_player1(game):
    assert game.turn == game.player1


def test_game_starts_in_playing_status(game):
    assert game.status == Status.PLAYING


def test_game_starts_without_winner(game):
    assert game.winner is None



#Move validation


def test_valid_move_is_accepted(game):
    assert game.move(0, 0) is True


def test_valid_move_updates_board(game):
    game.move(1, 1)

    assert game.board[1][1] == Symbol.X


def test_move_in_empty_cell_is_accepted(game):
    game.move(0, 0)
    assert game.move(0, 1) is True


def test_move_in_occupied_cell_is_rejected(game):
    game.move(0, 0)

    assert game.move(0, 0) is False


def test_rejected_move_does_not_change_board(game):
    game.move(0, 0)
    original_board = [row[:] for row in game.board]

    game.move(0, 0)

    assert game.board == original_board


def test_rejected_move_does_not_switch_turn(game):
    game.move(0, 0)
    current_turn = game.turn

    game.move(0, 0)

    assert game.turn == current_turn


# Turn management

def test_turn_switches_after_valid_move(game):
    game.move(0, 0)

    assert game.turn == game.player2


def test_turn_switches_back_after_second_move(game):
    game.move(0, 0)
    game.move(1, 0)

    assert game.turn == game.player1


def test_turn_does_not_switch_after_rejected_move(game):
    game.move(0, 0)
    current_turn = game.turn

    game.move(0, 0)

    assert game.turn == current_turn


#Win detection


WINNING_COMBINATIONS = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


@pytest.mark.parametrize("combination", WINNING_COMBINATIONS)
def test_all_eight_winning_combinations_are_detected(game, combination):
    for row, col in combination:
        game.board[row][col] = Symbol.X

    assert game.check_winner(game.player1) is True


def test_player_without_winning_combination_is_not_winner(game):
    game.board[0] = [Symbol.X, Symbol.X, Symbol.O]

    assert game.check_winner(game.player1) is False


def test_winning_move_updates_game_status(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1

    game.move(0, 2)

    assert game.status == Status.WON


def test_winning_player_is_recorded(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1

    game.move(0, 2)

    assert game.winner == game.player1


def test_game_does_not_switch_turn_after_winning_move(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1

    game.move(0, 2)

    assert game.turn == game.player1



#Draw detection


DRAW_BOARD = [
    [Symbol.X, Symbol.O, Symbol.X],
    [Symbol.X, Symbol.O, Symbol.O],
    [Symbol.O, Symbol.X, Symbol.X],
]


def test_full_board_without_winner_is_draw(game):
    game.board = [row[:] for row in DRAW_BOARD]

    game.update_status()

    assert game.status == Status.DRAW


def test_draw_has_no_winner(game):
    game.board = [row[:] for row in DRAW_BOARD]

    game.update_status()

    assert game.winner is None


def test_draw_does_not_switch_turn(game):
    game.board = [row[:] for row in DRAW_BOARD]
    current_turn = game.turn

    game.update_status()

    assert game.turn == current_turn


#Game over behaviour


def test_move_is_rejected_after_win(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1
    game.move(0, 2)

    assert game.move(1, 1) is False


def test_board_does_not_change_after_win(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1
    game.move(0, 2)

    original_board = [row[:] for row in game.board]

    game.move(1, 1)

    assert game.board == original_board


def test_move_is_rejected_after_draw(game):
    game.board = [row[:] for row in DRAW_BOARD]
    game.update_status()

    assert game.move(0, 0) is False


def test_move_is_rejected_after_game_ends_even_if_cell_is_empty(game):
    game.board[0] = [Symbol.X, Symbol.X, None]
    game.turn = game.player1
    game.move(0, 2)

    assert game.board[1][1] is None
    assert game.move(1, 1) is False
