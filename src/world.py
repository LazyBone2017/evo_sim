import random

import pygame
from food import Food


class World:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.cells = []
        self.foods = []

    def add_cells(self, cells):
        for cell in cells:
            self.cells.append(cell)

    def add_food(self, food):
        self.foods.append(food)

    def update(self, dt, width, height):
        for _ in range(1):
            x = random.randint(1, width - 1)
            y = random.randint(1, height - 1)
            self.add_food(Food(pygame.Vector2(x,y)))
        for c in self.cells:
            c.update(dt, self)
            if c.should_die():
                self.cells.remove(c)
                self.add_food(Food(c.pos))
            if c.should_reproduce():
                self.add_cells(c.reproduce())

    def draw(self, surface):
        surface.fill((25, 25, 28))  # dark background
        for c in self.cells:
            c.draw(surface)
        for food in self.foods:
            food.draw(surface)


