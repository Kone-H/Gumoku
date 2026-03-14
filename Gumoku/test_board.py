from board import Board
from stone import Stone


def test_board_dimensions():
    # Create the board directly here
    board = Board(10, 40, 20)

    assert len(board.grid) == 11
    assert len(board.grid[0]) == 11
    assert board.get_stone_count() == 0


def test_get_nearest_intersection():
    board = Board(10, 40, 20)

    # Exact intersection click
    row, col = board.get_nearest_intersection(60, 60)
    assert row == 1
    assert col == 1

    # Click too far away
    row, col = board.get_nearest_intersection(-50, -50)
    assert row is None
    assert col is None


def test_place_stone():
    board = Board(10, 40, 20)
    stone = Stone(True)

    board.place_stone(5, 5, stone)

    assert board.is_empty(5, 5) is False
    assert board.grid[5][5] == stone
    assert board.get_stone_count() == 1


def test_change_player():
    board = Board(10, 40, 20)

    assert board.change_player(True) is False
    assert board.change_player(False) is True


def test_is_full():
    tiny_board = Board(1, 40, 20)
    stone = Stone(True)

    tiny_board.place_stone(0, 0, stone)
    tiny_board.place_stone(0, 1, stone)
    tiny_board.place_stone(1, 0, stone)
    assert tiny_board.is_full() is False

    tiny_board.place_stone(1, 1, stone)
    assert tiny_board.is_full() is True
