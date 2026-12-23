import pytest

from game import *

def test_initial_state():
    state = initial_state()

    assert len(state) == 3
    assert all(len(row) == 3 for row in state)
    assert all(cell is None for row in state for cell in row)

def test_player_x_starts():
    state = initial_state()

    assert player(state) == Symbol.X


def test_player_o_turn():
    state = [
        [Symbol.X, None, None],
        [None, Symbol.O, None],
        [None, None, None]
    ]

    assert player(state) == Symbol.X  # Equal counts


def test_player_x_turn():
    state = [
        [Symbol.X, None, None],
        [None, Symbol.O, None],
        [None, None, Symbol.X]
    ]

    assert player(state) == Symbol.O

def test_actions_empty_board():
    state = initial_state()

    assert len(actions(state)) == 9
    assert actions(state) == {
        (0, 0), (0, 1), (0, 2),
        (1, 0), (1, 1), (1, 2),
        (2, 0), (2, 1), (2, 2)
    }


def test_actions_partially_filled_board():
    state = [
        [Symbol.X, None, None],
        [None, Symbol.O, None],
        [None, None, Symbol.X]
    ]

    assert actions(state) == {
        (0, 1), (0, 2),
        (1, 0), (1, 2),
        (2, 0), (2, 1)
    }


def test_actions_full_board():
    state = [
        [Symbol.X, Symbol.O, Symbol.X],
        [Symbol.O, Symbol.X, Symbol.O],
        [Symbol.O, Symbol.X, Symbol.O]
    ]

    assert actions(state) == set()

def test_result_places_correct_symbol():
    state = initial_state()

    new_state = result(state, (1, 1))

    assert new_state[1][1] == Symbol.X


def test_result_does_not_modify_original_state():
    state = initial_state()

    new_state = result(state, (1, 1))

    assert state[1][1] is None
    assert new_state is not state


def test_result_preserves_existing_moves():
    state = [
        [Symbol.X, None, None],
        [None, Symbol.O, None],
        [None, None, None]
    ]

    new_state = result(state, (2, 2))

    assert new_state == [
        [Symbol.X, None, None],
        [None, Symbol.O, None],
        [None, None, Symbol.X]
    ]

def test_result_rejects_move_after_win():
    state = [
        [Symbol.X, Symbol.X, Symbol.X],
        [Symbol.O, None, Symbol.O],
        [None, None, None]
    ]

    with pytest.raises(ValueError):
        result(state, (1, 1))

def test_result_rejects_occupied_cell():
    state = initial_state()
    state[1][1] = Symbol.X

    with pytest.raises(ValueError):
        result(state, (1, 1))
        
def test_winner_x():
    state = [
        [Symbol.X, Symbol.X, Symbol.X],
        [Symbol.O, None, Symbol.O],
        [None, None, None]
    ]

    assert winner(state) == Symbol.X


def test_winner_o():
    state = [
        [Symbol.X, None, Symbol.X],
        [Symbol.O, Symbol.O, Symbol.O],
        [None, Symbol.X, None]
    ]

    assert winner(state) == Symbol.O


def test_winner_diagonal():
    state = [
        [Symbol.X, Symbol.O, None],
        [None, Symbol.X, Symbol.O],
        [None, None, Symbol.X]
    ]

    assert winner(state) == Symbol.X


def test_winner_no_winner():
    state = [
        [Symbol.X, Symbol.O, Symbol.X],
        [Symbol.O, Symbol.X, Symbol.O],
        [Symbol.O, Symbol.X, None]
    ]

    assert winner(state) is None


def test_terminal_winning_state():
    state = [
        [Symbol.X, Symbol.X, Symbol.X],
        [Symbol.O, None, Symbol.O],
        [None, None, None]
    ]

    assert terminal(state) is True


def test_terminal_draw():
    state = [
        [Symbol.X, Symbol.O, Symbol.X],
        [Symbol.O, Symbol.X, Symbol.O],
        [Symbol.O, Symbol.X, Symbol.O]
    ]

    assert terminal(state) is True


def test_terminal_ongoing_game():
    state = [
        [Symbol.X, Symbol.O, None],
        [None, Symbol.X, None],
        [None, None, Symbol.O]
    ]

    assert terminal(state) is False

def test_utility_x_wins():
    state = [
        [Symbol.X, Symbol.X, Symbol.X],
        [Symbol.O, None, Symbol.O],
        [None, None, None]
    ]

    assert utility(state) == 1


def test_utility_o_wins():
    state = [
        [Symbol.X, None, Symbol.X],
        [Symbol.O, Symbol.O, Symbol.O],
        [None, Symbol.X, None]
    ]

    assert utility(state) == -1


def test_utility_draw():
    state = [
        [Symbol.X, Symbol.O, Symbol.X],
        [Symbol.O, Symbol.X, Symbol.O],
        [Symbol.O, Symbol.X, Symbol.O]
    ]

    assert utility(state) == 0


def test_utility_non_terminal_state():
    state = initial_state()

    with pytest.raises(ValueError):
        utility(state)

