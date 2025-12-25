import numpy as np
import math
import random
import time
import pygame
import sys

BOARD_ROWS = 6
BOARD_COLS = 7
EMPTY_SLOT = 0
HUMAN_PIECE = 1
AI_PIECE = 2

def create_board():
    return np.zeros((BOARD_ROWS, BOARD_COLS), dtype=int)

def is_valid_location(board, col):
    return board[0][col] == EMPTY_SLOT

def get_next_open_row(board, col):
    for r in range(BOARD_ROWS - 1, -1, -1):
        if board[r][col] == EMPTY_SLOT:
            return r
    return None

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def check_win(board, piece):
    # Check horizontal, vertical, and diagonal locations for a win
    # Horizontal
    for c in range(BOARD_COLS - 3):
        for r in range(BOARD_ROWS):
            if all(board[r][c+i] == piece for i in range(4)):
                return True
    # Vertical
    for c in range(BOARD_COLS):
        for r in range(BOARD_ROWS - 3):
            if all(board[r+i][c] == piece for i in range(4)):
                return True
    # Positively sloped diagonals
    for c in range(BOARD_COLS - 3):
        for r in range(BOARD_ROWS - 3):
            if all(board[r+i][c+i] == piece for i in range(4)):
                return True
    # Negatively sloped diagonals
    for c in range(BOARD_COLS - 3):
        for r in range(3, BOARD_ROWS):
            if all(board[r-i][c+i] == piece for i in range(4)):
                return True
    return False

def get_valid_locations(board):
    return [col for col in range(BOARD_COLS) if is_valid_location(board, col)]

def is_terminal_node(board):
    return check_win(board, HUMAN_PIECE) or check_win(board, AI_PIECE) or len(get_valid_locations(board)) == 0

 


def evaluate_window(window, piece):
    score = 0
    opponent_piece = HUMAN_PIECE if piece == AI_PIECE else AI_PIECE
    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(EMPTY_SLOT) == 1:
        score += 5
    elif window.count(piece) == 2 and window.count(EMPTY_SLOT) == 2:
        score += 2
    if window.count(opponent_piece) == 3 and window.count(EMPTY_SLOT) == 1:
        score -= 4
    return score

def score_position(board, piece):
    score = 0
    center_array = [int(i) for i in list(board[:, BOARD_COLS // 2])]
    score += center_array.count(piece) * 3
    # Horizontal
    for r in range(BOARD_ROWS):
        row_array = [int(i) for i in list(board[r, :])]
        for c in range(BOARD_COLS - 3):
            window = row_array[c:c+4]
            score += evaluate_window(window, piece)
    # Vertical
    for c in range(BOARD_COLS):
        col_array = [int(i) for i in list(board[:, c])]
        for r in range(BOARD_ROWS - 3):
            window = col_array[r:r+4]
            score += evaluate_window(window, piece)
    # Diagonals
    for r in range(BOARD_ROWS - 3):
        for c in range(BOARD_COLS - 3):
            window_pos = [board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window_pos, piece)
            window_neg = [board[r+3-i][c+i] for i in range(4)]
            score += evaluate_window(window_neg, piece)
    return score

def minimax(board, depth, alpha, beta, is_maximizing_player):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)
    if depth == 0 or is_terminal:
        if is_terminal:
            if check_win(board, AI_PIECE):
                return (None, 10000000)
            elif check_win(board, HUMAN_PIECE):
                return (None, -10000000)
            else: # Draw
                return (None, 0)
        else: # Depth is zero
            return (None, score_position(board, AI_PIECE))

    if is_maximizing_player:
        value = -math.inf
        best_col = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            temp_board = board.copy()
            drop_piece(temp_board, row, col, AI_PIECE)
            new_score = minimax(temp_board, depth-1, alpha, beta, False)[1]
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value
    else: # Minimizing player
        value = math.inf
        best_col = random.choice(valid_locations)
        for col in valid_locations:
            row = get_next_open_row(board, col)
            temp_board = board.copy()
            drop_piece(temp_board, row, col, HUMAN_PIECE)
            new_score = minimax(temp_board, depth-1, alpha, beta, True)[1]
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value

SQUARESIZE = 100
WIDTH = BOARD_COLS * SQUARESIZE
HEIGHT = (BOARD_ROWS + 1) * SQUARESIZE
SIZE = (WIDTH, HEIGHT)
RADIUS = int(SQUARESIZE / 2 - 5)

# Colors
BLUE = (0, 0, 200)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

def draw_board(screen, board):
    for c in range(BOARD_COLS):
        for r in range(BOARD_ROWS):
            # Draw the blue board rectangle
            pygame.draw.rect(screen, BLUE, (c * SQUARESIZE, r * SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
            # Draw the empty slots (black circles)
            if board[r][c] == EMPTY_SLOT:
                pygame.draw.circle(screen, BLACK, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
            # Draw Human's pieces 
            elif board[r][c] == HUMAN_PIECE:
                pygame.draw.circle(screen, RED, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
            # Draw AI's pieces
            else:
                pygame.draw.circle(screen, YELLOW, (int(c * SQUARESIZE + SQUARESIZE / 2), int(r * SQUARESIZE + SQUARESIZE + SQUARESIZE / 2)), RADIUS)
    pygame.display.update()

def main():
    board = create_board()
    game_over = False
    turn = random.choice([0, 1]) # 0 for Human, 1 for Agent

    pygame.init()
    screen = pygame.display.set_mode(SIZE)
    pygame.display.set_caption("Connect Four")
    myfont = pygame.font.SysFont("monospace", 75)

    # Initial draw of the board
    draw_board(screen, board)

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            # human player input
            if event.type == pygame.MOUSEBUTTONDOWN and turn == 0 and not game_over:
                posx = event.pos[0]
                col = int(math.floor(posx / SQUARESIZE))

                if is_valid_location(board, col):
                    row = get_next_open_row(board, col)
                    drop_piece(board, row, col, HUMAN_PIECE)
                    draw_board(screen, board)

                    if check_win(board, HUMAN_PIECE):
                        label = myfont.render("You Win!!", 1, RED)
                        screen.blit(label, (40, 10))
                        game_over = True
                    
                    turn = 1 # Switch turn to AI

            # Clear the top part of the screen for text
            pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
            
            # Display whose turn it is
            if turn == 0 and not game_over:
                label = pygame.font.SysFont("monospace", 40).render("your turn (click a column)", 1, RED)
                screen.blit(label, (40, 25))
            elif turn == 1 and not game_over:
                label = pygame.font.SysFont("monospace", 40).render("agent is thinking...", 1, YELLOW)
                screen.blit(label, (40, 25))
            pygame.display.update()

        if turn == 1 and not game_over:
            # agent uses minimax to find the best move. Depth 5 is a reasonable difficulty.
            col, minimax_score = minimax(board, 5, -math.inf, math.inf, True)

            if is_valid_location(board, col):
                time.sleep(0.5) # Add a small delay to simulate thinking
                row = get_next_open_row(board, col)
                drop_piece(board, row, col, AI_PIECE)
                draw_board(screen, board)

                if check_win(board, AI_PIECE):
                    # Clear the top text before showing the result
                    pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                    label = myfont.render("agent wins!!", 1, YELLOW)
                    screen.blit(label, (40, 10))
                    game_over = True

                turn = 0 # Switch turn to Human
        
        # Check for a draw
        if len(get_valid_locations(board)) == 0 and not game_over:
            pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
            label = myfont.render("it's a draw!:)", 1, WHITE)
            screen.blit(label, (40, 10))
            game_over = True

        if game_over:
            pygame.display.update()
            pygame.time.wait(10000) # Wait 10 seconds before closing

if __name__ == "__main__":
    main()