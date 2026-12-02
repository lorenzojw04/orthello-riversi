#i found this template online which uses the pytest module to test each function
import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from components import initialise_board, legal_move

def test_initialise_board_even_size():
    board = initialise_board(8)
    assert len(board) == 8
    assert len(board[0]) == 8

def test_initialise_board_invalid_size():
    with pytest.raises(ValueError):
        initialise_board(7)

def test_legal_move_valid():
    board = initialise_board(8)
    # Use the actual piece names from your board ("Dark " / "Light")
    assert (
        legal_move("Dark ", (2, 3), board) or
        legal_move("Dark ", (3, 2), board) or
        legal_move("Dark ", (4, 5), board) or
        legal_move("Dark ", (5, 4), board)
    )

def test_legal_move_invalid():
    board = initialise_board(8)
    # Top-left corner should be invalid at start
    assert legal_move("Dark ", (0, 0), board) is False
