import pygame
from game import *

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 800

BOARD_SIZE = 600
CELL_SIZE = BOARD_SIZE // 3

HEADER_HEIGHT = 100
FOOTER_HEIGHT = 100

board = initial_state()

pygame.init()

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Tic Tac Toe")
font = pygame.font.Font(None, 36)
restart_button = pygame.Rect(200, 720, 200, 60)
button_text = font.render("Restart", True, (255, 255, 255))
button_text_rect = button_text.get_rect(center=restart_button.center)

def draw_x(x, y):
    pygame.draw.line(screen, (255, 255, 255), (x - 80, y - 80), (x + 80, y + 80))
    pygame.draw.line(screen, (255, 255, 255), (x + 80, y - 80), (x - 80, y + 80))

def draw_o(x, y):
    pygame.draw.circle(screen, (255, 255, 255), (x, y), (80), width= 1)

def draw_symbol(x, y, symbol):
    if symbol == Symbol.X:
        draw_x(x, y)
    else:
        draw_o(x, y)

running = True

while running:
    screen.fill((0, 0, 0))
    pygame.draw.line(screen, (255, 255, 255), (0, HEADER_HEIGHT), (BOARD_SIZE, HEADER_HEIGHT))
    pygame.draw.line(screen, (255, 255, 255), (0, BOARD_SIZE + HEADER_HEIGHT), (BOARD_SIZE, BOARD_SIZE + HEADER_HEIGHT))
    pygame.draw.line(screen, (255, 255, 255), (CELL_SIZE, HEADER_HEIGHT), (CELL_SIZE, BOARD_SIZE + HEADER_HEIGHT))
    pygame.draw.line(screen, (255, 255, 255), (CELL_SIZE * 2, HEADER_HEIGHT), (CELL_SIZE * 2, BOARD_SIZE + HEADER_HEIGHT))
    pygame.draw.line(screen, (255, 255, 255), (0, CELL_SIZE + HEADER_HEIGHT), (BOARD_SIZE, CELL_SIZE + HEADER_HEIGHT))
    pygame.draw.line(screen, (255, 255, 255), (0, CELL_SIZE * 2 + HEADER_HEIGHT), (BOARD_SIZE, CELL_SIZE * 2 + HEADER_HEIGHT))
    pygame.draw.rect(screen, (100, 100, 100), restart_button)
    screen.blit(button_text, button_text_rect)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos 
            if 0 <= mouse_x < BOARD_SIZE and HEADER_HEIGHT <= mouse_y < BOARD_SIZE + HEADER_HEIGHT:  
                row = (mouse_y - HEADER_HEIGHT) // CELL_SIZE
                col = mouse_x // CELL_SIZE
                move = (row, col)
                if not terminal(board) and move in actions(board):
                    board = result(board, move)
            elif restart_button.collidepoint(mouse_x, mouse_y):
                board = initial_state()
                           
    for row, cells in enumerate(board):
        for col, symbol in enumerate(cells):
            if symbol is not None:
                center_x = col * CELL_SIZE + CELL_SIZE // 2 
                center_y = row * CELL_SIZE + HEADER_HEIGHT + CELL_SIZE // 2
                draw_symbol(center_x, center_y, symbol)

    if not terminal(board):
        symbol = player(board)
        text = font.render(f"Player {symbol.value.upper()}'s turn", True, (255, 255, 255))
    else:
        game_winner = winner(board)    
        if game_winner is not None:
            text = font.render(f"Player {game_winner.value.upper()} won", True, (255, 255, 255))
        else:
            text = font.render(f"Draw", True, (255, 255, 255))

    text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, HEADER_HEIGHT // 2))
    screen.blit(text, text_rect)
    pygame.display.flip()
    clock.tick(60)
 
pygame.quit()
