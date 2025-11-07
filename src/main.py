import random
import sys

import pygame

from cells.HunterCell import HunterCell
from cells.BasicCell import BasicCell
from food import Food
from world import World


class Simulation:
    def __init__(self, width=800, height=600):
        pygame.init()
        pygame.display.set_caption("Evolution Simulator")
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.width = width
        self.height = height
        self.world = World(width, height)

        # Add a few starter cells at random positions
        for _ in range(30):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            self.world.add_cells([BasicCell(pygame.Vector2(x, y))])

        for _ in range (100):
            x = random.randint(1, width - 1)
            y = random.randint(1, height - 1)
            self.world.add_food(Food(pygame.Vector2(x,y)))

        for _ in range(1):
            x = random.randint(50, width - 50)
            y = random.randint(50, height - 50)
            self.world.add_cells([HunterCell(pygame.Vector2(x, y))])

    def run(self):
        while True:
            dt = self.clock.tick(60) / 1000.0  # delta time (seconds)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # update world + render
            self.world.update(dt, self.width, self.height)
            self.world.draw(self.screen)
            pygame.display.flip()


# ---------- Entry ----------
if __name__ == "__main__":
    sim = Simulation()
    sim.run()