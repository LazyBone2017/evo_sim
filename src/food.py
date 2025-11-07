import pygame


class Food:
    def __init__(self, pos):
        self.pos = pygame.math.Vector2(pos)

    def draw(self, surface):
        pygame.draw.circle(surface, (0, 255, 255), self.pos, 1)
