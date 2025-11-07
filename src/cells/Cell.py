import random

import pygame


class Cell:
    def __init__(self, pos, radius=5, color=(0, 200, 50), energy_consumption=0.1, speed=0):
        self.pos = pygame.math.Vector2(pos)
        self.vel = pygame.math.Vector2(random.uniform(-1,1), random.uniform(-1,1)).normalize() * speed
        self.speed = speed
        self.radius = radius
        self.color = color
        self.energy = 100
        self.age = 0
        self.energy_consumption = energy_consumption

    def update(self, dt, world):
        self.pos += self.vel * dt
        self.age += dt
        self.energy -= self.energy_consumption * dt

        # Bounce at edges
        if self.pos.x < self.radius or self.pos.x > world.width - self.radius:
            self.vel.x *= -1
        if self.pos.y < self.radius or self.pos.y > world.height - self.radius:
            self.vel.y *= -1

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, self.pos, self.radius)

    def mutate(self):
        """Return a slightly modified copy of self."""
        clone = self.__class__(self.pos)
        clone.vel = self.vel.rotate(random.uniform(0, 360))
        clone.energy_consumption *= random.uniform(0.9, 1.1)
        clone.energy = self.energy / 2
        return clone

    def should_die(self):
        return self.energy <= 0