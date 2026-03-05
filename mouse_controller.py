import pygame
from cartesian_plane import screen_to_world, HALF_GRID


def handle_mouse(event, polygon):
    if event.type == pygame.MOUSEBUTTONDOWN:
        if not polygon.finished:
            px, py = pygame.mouse.get_pos()
            world_point = screen_to_world(px, py)

            if (
                -HALF_GRID <= world_point.x <= HALF_GRID
                and -HALF_GRID <= world_point.y <= HALF_GRID
            ):
                polygon.add_point(world_point)
