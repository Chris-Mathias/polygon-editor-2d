import pygame
from cartesian_plane import world_to_screen

POINT_COLOR = (240, 240, 240)
POLYGON_COLOR = (0, 200, 255)
CENTROID_COLOR = (255, 80, 80)
TEXT_COLOR = (255, 255, 255)

POINT_RADIUS = 5


def draw_polygon(screen, polygon):
    if len(polygon.points) >= 2:
        for i in range(len(polygon.points) - 1):
            pygame.draw.line(
                screen,
                POLYGON_COLOR,
                world_to_screen(polygon.points[i]),
                world_to_screen(polygon.points[i + 1]),
                2,
            )

    if polygon.finished and len(polygon.points) >= 3:
        pygame.draw.line(
            screen,
            POLYGON_COLOR,
            world_to_screen(polygon.points[-1]),
            world_to_screen(polygon.points[0]),
            2,
        )


def draw_points(screen, polygon):
    for p in polygon.points:
        pygame.draw.circle(screen, POINT_COLOR, world_to_screen(p), POINT_RADIUS)


def draw_centroid(screen, polygon):
    c = polygon.centroid()
    if c:
        pygame.draw.circle(screen, CENTROID_COLOR, world_to_screen(c), 7)


def draw_ui(screen, polygon, font):
    screen.blit(font.render("ENTER: Finalizar", True, TEXT_COLOR), (20, 20))
    screen.blit(font.render("R: Resetar", True, TEXT_COLOR), (20, 45))

    if polygon.finished:
        area = abs(polygon.area())
        screen.blit(font.render(f"Área: {area:.2f}", True, TEXT_COLOR), (20, 80))
        screen.blit(
            font.render(f"Orientação: {polygon.orientation()}", True, TEXT_COLOR),
            (20, 105),
        )
