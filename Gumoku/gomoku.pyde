from board import Board
from stone import Stone
from game_controller import Controller


WIDTH = 600
HEIGHT = 600
MARGIN = 50
WAITTIME = 1000
last_move = 0
CELL_NUM = 14
CELL_SIZE = (WIDTH - 2 * MARGIN) / CELL_NUM

board = None
current_player = True
game_over = False
winner = None  # Track who won: True for player, False for computer, None for draw

def setup():
    global board, controller
    size(WIDTH, HEIGHT)
    board = Board(CELL_NUM, CELL_SIZE, MARGIN)
    board.draw()
    controller = Controller(board)

def draw():
    """Main draw loop"""
    global current_player, game_over, last_move, winner

    if game_over:
        return

    # Computer's Turn
    if not current_player and millis() - last_move > WAITTIME:
        row, col = controller.computer_turn(current_player)

        # Check if Computer won
        if controller.winner_detect(current_player, row, col):
            game_over = True
            winner = False  # Computer wins
            print('Computer wins')
            handle_game_end()
            return
        
        # Check for Draw
        if board.is_full():
            game_over = True
            winner = None  # Draw
            print('draw')
            handle_game_end()
            return

        current_player = board.change_player(current_player) #
        last_move = millis()

def mousePressed():
    """Handle mouse clicks to place stones"""
    global current_player, game_over, last_move, winner

    if game_over:
        print('game_over')
        return

    if current_player is True:
        row, col = board.get_nearest_intersection(mouseX, mouseY)

        if row is not None and col is not None:
            if board.is_empty(row, col):
                controller.player_turn(current_player, row, col)

                # Check if Player won
                if controller.winner_detect(current_player, row, col):
                    game_over = True
                    winner = True 
                    print('You win')
                    handle_game_end()
                    return

                current_player = board.change_player(current_player)

                if board.is_full():
                    game_over = True 
                    winner = None
                    print('draw')
                    handle_game_end()
                    return
                    
                last_move = millis()

def input(message=''):
    from javax.swing import JOptionPane
    return JOptionPane.showInputDialog(frame, message)

def handle_game_end():
    global winner
    
    #Prompt for name regardless of outcome
    player_name = input('Enter your name:')
    
    # If user cancels or enters empty string, we can't save "their" name.
    if not player_name:
        print('No name entered.')
        # If the human won but didn't enter a name, we can't record the score.
        if winner is True: 
            return

    # 2. Check game result
    if winner is None:
        # Draw: Treat as two losses, do not update scores file
        print('Game ended in a draw. No scores updated.') #
        return
    
    # 3. Determine Winner Name
    winner_name_to_record = ""
    
    if winner is True:
        winner_name_to_record = player_name
    else:
        # If computer wins, we record "Computer" (or prompt for it, but standard is fixed)
        winner_name_to_record = "Computer"

    # 4. Update the file
    update_scores(winner_name_to_record)

def read_scores():
    """Read scores from file and return as dictionary {name: score}"""
    scores = {}
    try:
        # Check if file exists to avoid errors on first run
        with open('scores.txt', 'r') as f:
            for line in f: #
                line = line.strip()
                if line:
                    # Split by the last space to handle names with spaces (e.g. "Mary Jane 5")
                    parts = line.rsplit(' ', 1) #
                    if len(parts) == 2:
                        name = parts[0]
                        # Convert score to int, ignore malformed lines
                        try:
                            score = int(parts[1])
                            scores[name] = score
                        except ValueError:
                            pass
    except:
        # If file doesn't exist or error occurs, return empty dict
        pass
    return scores

def write_scores(scores):
    """Write scores to file in sorted order (highest to lowest)"""
    # Sort by score in descending order (highest score first)
    # items() returns list of (key, value) tuples. x[1] is the score.
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    with open('scores.txt', 'w') as f:
        for name, score in sorted_scores:
            f.write('{} {}\n'.format(name, score))

def update_scores(winner_name): #
    """Increment the winner's score and save to file"""
    scores = read_scores()

    if winner_name in scores:
        scores[winner_name] += 1
    else:
        scores[winner_name] = 1

    write_scores(scores)
