class Stone:

    def __init__(self, player):
        """Create a stone for the given player (1=black, 2=white)"""
        self.player = player
        self.STONE_RADIUS = 15

    def draw(self, x, y):
        """Draw the stone at the given position"""       
        # Draw stone
        if self.player == True:  # Black stone
            fill(0)
        else:  # White stone
            fill(255)

        stroke(0)
        strokeWeight(1)
        ellipse(x, y, self.STONE_RADIUS * 2, self.STONE_RADIUS * 2)
