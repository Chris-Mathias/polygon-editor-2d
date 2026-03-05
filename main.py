import pygame
from polygon import Polygon
from cartesian_plane import draw_grid, WIDTH, HEIGHT, BG_COLOR
from renderer import draw_polygon, draw_points, draw_centroid, draw_ui
from mouse_controller import handle_mouse
from keyboard_controller import handle_keyboard

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Polígono 2D - Plano Cartesiano")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 18)

polygon = Polygon()

running = True
while running:
    clock.tick(60)
    screen.fill(BG_COLOR)

    draw_grid(screen)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        handle_mouse(event, polygon)
        handle_keyboard(event, polygon)

    draw_polygon(screen, polygon)
    draw_points(screen, polygon)
    draw_centroid(screen, polygon)
    draw_ui(screen, polygon, font)

    pygame.display.flip()

pygame.quit()
