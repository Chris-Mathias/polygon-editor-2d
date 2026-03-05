import pygame


def handle_keyboard(event, polygon):
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN:
            polygon.finish()

        if event.key == pygame.K_r:
            polygon.reset()
