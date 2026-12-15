import pygame
from game import *

player1 = Player("Player 1", Symbol.X)
player2 = Player("Player 2", Symbol.O)
game = TicTacToe(player1, player2)

pygame.init()

screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
pygame.display.set_caption("Tic Tac Toe")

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
    pygame.draw.line(screen, (255, 255, 255), (200, 0), (200, 600))
    pygame.draw.line(screen, (255, 255, 255), (400, 0), (400, 600))
    pygame.draw.line(screen, (255, 255, 255), (0, 200), (600, 200))
    pygame.draw.line(screen, (255, 255, 255), (0, 400), (600, 400))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            row = mouse_y // 200
            col = mouse_x // 200
            game.move(row, col)
                           
    for row, cells in enumerate(game.board):
        for col, symbol in enumerate(cells):
            if symbol is not None:
                center_x = col * 200 + 100
                center_y = row * 200 + 100
                draw_symbol(center_x, center_y, symbol)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
