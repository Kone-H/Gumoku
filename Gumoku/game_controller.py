from board import Board
from stone import Stone


class Controller:
    def __init__(self, board):
        self.board = board

    def player_turn(self, current_player, row, col):
        if self.board.is_empty(row, col):
            stone = Stone(current_player)
            self.board.place_stone(row, col, stone)

            self.board.draw()

    def computer_turn(self, current_player):

        row, col = self.board.computer_choice()
        stone = Stone(current_player)

        self.board.place_stone(row, col, stone)
        self.board.draw()
        return row, col

    def winner_detect(self, current_player, row, col):

        directions = [(1, 0), (0, 1), (1, 1), (1, -1)]

        for dr, dc in directions:
            count = 1

            for i in range(1, 5):
                r, c = row + dr * i, col + dc * i

                if not (0 <= r <= self.board.cell_num
                        and 0 <= c <= self.board.cell_num):
                    break

                stone = self.board.grid[r][c]
                if stone is None or stone.player != current_player:
                    break
                count += 1

            for i in range(1, 5):
                r, c = row - dr * i, col - dc * i
                if not (0 <= r <= self.board.cell_num
                        and 0 <= c <= self.board.cell_num):
                    break
                stone = self.board.grid[r][c]
                if stone is None or stone.player != current_player:
                    break
                count += 1

            if count >= 5:
                return True

        return False
