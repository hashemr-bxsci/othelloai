import asyncio
import time

import pygame

from model import Othello
from agent import MinimaxBot

# Window and board layout
CELL = 80
BOARD_SIZE = CELL * Othello.SIZE
WINDOW_SIZE = BOARD_SIZE + 80
BOARD_X = (WINDOW_SIZE - BOARD_SIZE) // 2
BOARD_Y = (WINDOW_SIZE - BOARD_SIZE) // 2

# Colors
GRAY = (128, 128, 128)
GREEN = (0, 128, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
MOVE_RING = (100, 100, 100)

DEPTH = 3
AI_DELAY = 0.4  # seconds to wait so you can see your own move first


def cell_center(row, col):
    return (BOARD_X + col * CELL + CELL // 2,
            BOARD_Y + row * CELL + CELL // 2)


def draw(screen, game, show_moves):
    screen.fill(GRAY)
    pygame.draw.rect(screen, GREEN, (BOARD_X, BOARD_Y, BOARD_SIZE, BOARD_SIZE))

    # Thin black grid lines
    for i in range(Othello.SIZE + 1):
        pos = i * CELL
        pygame.draw.line(screen, BLACK,
                         (BOARD_X + pos, BOARD_Y),
                         (BOARD_X + pos, BOARD_Y + BOARD_SIZE), 2)
        pygame.draw.line(screen, BLACK,
                         (BOARD_X, BOARD_Y + pos),
                         (BOARD_X + BOARD_SIZE, BOARD_Y + pos), 2)

    # Outlined circles for legal moves
    if show_moves:
        for row, col in game.get_legal_moves():
            pygame.draw.circle(screen, MOVE_RING, cell_center(row, col),
                               CELL * 0.42, 4)

    # Discs
    for row in range(Othello.SIZE):
        for col in range(Othello.SIZE):
            piece = game.board[row][col]
            if piece == 'B':
                pygame.draw.circle(screen, BLACK, cell_center(row, col),
                                   CELL * 0.42)
            elif piece == 'W':
                pygame.draw.circle(screen, WHITE, cell_center(row, col),
                                   CELL * 0.42)

    pygame.display.flip()


def get_clicked_cell(position):
    x, y = position
    if not (BOARD_X <= x < BOARD_X + BOARD_SIZE):
        return None
    if not (BOARD_Y <= y < BOARD_Y + BOARD_SIZE):
        return None
    return (y - BOARD_Y) // CELL, (x - BOARD_X) // CELL


def make_caption(game, ai_thinking, note):
    if game.is_terminal():
        black, white = game.get_score()
        winner = game.check_winner()
        if winner == 'B':
            result = "Black wins"
        elif winner == 'W':
            result = "White wins"
        else:
            result = "Draw"
        return (f"Corner Compass - Game over: {result} "
                f"{black}-{white} (R to restart)")
    if ai_thinking:
        return "Corner Compass - AI is thinking..."
    if note:
        return "Corner Compass - " + note
    return "Corner Compass - Othello"


async def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    clock = pygame.time.Clock()

    game = Othello()
    agent = MinimaxBot(DEPTH)
    ai_task = None      # the AI search running in the background
    ai_started = 0
    note = ""
    caption = ""
    running = True

    while running:
        # Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    game = Othello()
                    ai_task = None  # ignore any search still running
                    note = ""
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                human_turn = (game.current_player == 'B'
                              and ai_task is None
                              and not game.is_terminal())
                cell = get_clicked_cell(event.pos)
                if human_turn and cell is not None:
                    if game.make_move(*cell):
                        note = ""

        # Automatically pass if the player to move has no legal moves
        if not game.is_terminal() and not game.get_legal_moves():
            note = ("Black" if game.current_player == 'B' else "White") \
                   + " has no legal moves - turn passed"
            game.pass_turn()

        # AI plays White. The search runs in a background thread so the
        # window keeps responding while it thinks.
        if not game.is_terminal() and game.current_player == 'W':
            if ai_task is None:
                ai_task = asyncio.create_task(
                    asyncio.to_thread(agent.get_move, game.clone()))
                ai_started = time.time()
            elif ai_task.done() and time.time() - ai_started >= AI_DELAY:
                move = ai_task.result()
                ai_task = None
                if move is not None:
                    game.make_move(*move)
                    note = ""

        # Drawing
        human_turn = (game.current_player == 'B'
                      and ai_task is None
                      and not game.is_terminal())
        draw(screen, game, human_turn)

        new_caption = make_caption(game, ai_task is not None, note)
        if new_caption != caption:
            caption = new_caption
            pygame.display.set_caption(caption)

        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
