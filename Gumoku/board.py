import random


class Board:
    def __init__(self, cell_num, cell_size, margin):
        self.cell_num = cell_num
        self.cell_size = cell_size
        self.margin = margin
        self.grid = [[None for _ in range(cell_num + 1)] for _ in range(cell_num + 1)]
        self.stone_count = 0

    def draw(self):
        """Draw the board and all stones"""
        # Draw background
        background(220, 179, 92)

        # Draw grid lines
        stroke(0)
        strokeWeight(2)

        # Vertical lines
        for i in range(self.cell_num + 1):
            line(self.margin + i * self.cell_size, self.margin,
                 self.margin + i * self.cell_size,
                 self.margin + self.cell_num * self.cell_size)

        # Horizontal lines
        for i in range(self.cell_num + 1):
            line(self.margin, self.margin + i * self.cell_size,
                 self.margin + self.cell_num * self.cell_size,
                 self.margin + i * self.cell_size)

        # Draw all stones
        for row in range(self.cell_num + 1):
            for col in range(self.cell_num + 1):
                if self.grid[row][col] is not None:
                    x = self.margin + col * self.cell_size
                    y = self.margin + row * self.cell_size
                    self.grid[row][col].draw(x, y)

    def get_nearest_intersection(self, mouse_x, mouse_y):
        """Find nearest intersection to mouse click"""
        # Calculate the nearest intersection
        col = int(round((mouse_x - self.margin) / float(self.cell_size)))
        row = int(round((mouse_y - self.margin) / float(self.cell_size)))

        # Check if within valid board range
        if 0 <= row <= self.cell_num and 0 <= col <= self.cell_num:
            # Calculate actual intersection position
            intersection_x = self.margin + col * self.cell_size
            intersection_y = self.margin + row * self.cell_size

            # Check if click is within tolerance range (30 pixels)
            tolerance = 30
            distance = ((mouse_x - intersection_x) ** 2
                        + (mouse_y - intersection_y) ** 2) ** 0.5

            if distance <= tolerance:
                return row, col

        return None, None

    def is_empty(self, row, col):
        """Check if position is empty"""
        return self.grid[row][col] is None

    def place_stone(self, row, col, stone):
        """Place a stone on the board"""
        self.grid[row][col] = stone
        self.stone_count += 1

    def is_full(self):
        """Check if board is completely full"""
        return self.stone_count >= (self.cell_num + 1) ** 2

    def get_stone_count(self):
        """Get total number of stones placed"""
        return self.stone_count

    def change_player(self, player):
        '''switch player and computer'''
        if player is True:
            return False
        else:
            return True

    def computer_choice(self):
        """Let computer to place a random stone"""
        while True:
            col = random.randint(0, self.cell_num)
            row = random.randint(0, self.cell_num)
            if self.grid[row][col] is None:
                return row, col

    def black_wins(self):
        print('you win')
        return True

    def winner_detect(self, current_player, row, col):
        '''detect if black or white wins
        based on current player'''
        sum = 0

        for i in range(4):
            # right
            if (0 <= row <= self.cell_num and
                0 <= col + i <= self.cell_num and
               self.grid[row][col + i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # left
            if (0 <= row <= self.cell_num and
                0 <= col - i <= self.cell_num and
               self.grid[row][col - i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row-i <= self.cell_num and
                0 <= col <= self.cell_num and
               self.grid[row-i][col] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row+i <= self.cell_num and
                0 <= col <= self.cell_num and
               self.grid[row+i][col] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row - i <= self.cell_num and
                0 <= col - i <= self.cell_num and
               self.grid[row-i][col - i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row + i <= self.cell_num and
                0 <= col + i <= self.cell_num and
               self.grid[row+i][col + i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row - i <= self.cell_num and
                0 <= col + i <= self.cell_num and
               self.grid[row-i][col + i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0

        for i in range(4):
            # right
            if (0 <= row + i <= self.cell_num and
                0 <= col - i <= self.cell_num and
               self.grid[row+i][col - i] == current_player):
                sum += 1
        if sum == 5:
            self.black_wins()
        sum = 0
