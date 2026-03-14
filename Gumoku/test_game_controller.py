from game_controller import Controller
from board import Board
from stone import Stone


def test_winner_detect_horizontal():
    board = Board(10, 40, 20)
    ctrl = Controller(board)
    black = Stone(True)

    # Place 5 stones in a row
    for i in range(5):
        board.place_stone(0, i, black)

    assert ctrl.winner_detect(True, 0, 4) is True


def test_winner_detect_vertical():
    board = Board(10, 40, 20)
    ctrl = Controller(board)
    white = Stone(False)

    # Place 5 stones in a column
    for i in range(5):
        board.place_stone(i, 0, white)

    assert ctrl.winner_detect(False, 4, 0) is True


def test_winner_detect_diagonal():
    board = Board(10, 40, 20)
    ctrl = Controller(board)
    black = Stone(True)

    # Place diagonal
    for i in range(5):
        board.place_stone(i, i, black)

    assert ctrl.winner_detect(True, 4, 4) is True


def test_no_winner():
    board = Board(10, 40, 20)
    ctrl = Controller(board)
    black = Stone(True)
    # Place only 4 stones
    for i in range(4):
        board.place_stone(0, i, black)

    assert ctrl.winner_detect(True, 0, 3) is False
