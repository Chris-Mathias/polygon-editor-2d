import pygame

WIDTH, HEIGHT = 800, 800
GRID_SIZE = 40
CELL_SIZE = 20
HALF_GRID = GRID_SIZE // 2

ORIGIN_X = WIDTH // 2
ORIGIN_Y = HEIGHT // 2

BG_COLOR = (20, 20, 20)
GRID_COLOR = (30, 30, 30)
AXIS_COLOR = (60, 60, 60)


class Point2d:
    def __init__(self, x, y):
        self.x = x
        self.y = y


def screen_to_world(px, py):
    x = (px - ORIGIN_X) / CELL_SIZE
    y = (ORIGIN_Y - py) / CELL_SIZE
    return Point2d(round(x), round(y))


def world_to_screen(p):
    px = ORIGIN_X + p.x * CELL_SIZE
    py = ORIGIN_Y - p.y * CELL_SIZE
    return int(px), int(py)


def draw_grid(screen):
    for i in range(-HALF_GRID, HALF_GRID + 1):
        x = ORIGIN_X + i * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))

        y = ORIGIN_Y + i * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

    pygame.draw.line(screen, AXIS_COLOR, (0, ORIGIN_Y), (WIDTH, ORIGIN_Y), 2)
    pygame.draw.line(screen, AXIS_COLOR, (ORIGIN_X, 0), (ORIGIN_X, HEIGHT), 2)
