import pygame
from cells.Cell import Cell
from cells.HunterCell import HunterCell
from food import Food


class BasicCell(Cell):
    def __init__(self, pos):
        super().__init__(pos, radius=3, color=(0, 255, 0), speed=40, energy_consumption=7)

    def update(self, dt, world):
        super().update(dt, world)
        nearest_food = min(list(world.foods), key=lambda c: self.pos.distance_to(c.pos), default=None)
        if (nearest_food.pos - self.pos).length() < self.radius:
            self.eat(nearest_food, world)


        """      # --- find nearest predator ---
        predators = [c for c in world.cells if isinstance(c, HunterCell)]
        if predators:
            predator = min(predators, key=lambda p: self.pos.distance_to(p.pos))

            # --- predator avoidance vector ---
            away_from_pred = (self.pos - predator.pos)
            if away_from_pred.length_squared() > 0:
                away_from_pred = away_from_pred.normalize()

        
        closest_x = 0 if (world.width - self.pos.x) > self.pos.x else world.width
        closest_y = 0 if (world.height - self.pos.y) > self.pos.y else world.height
        

        print((closest_x, closest_y)) """
                
    def should_reproduce(self):
        return self.energy > 100
    
    def eat(self, food: Food, world):
        world.foods.remove(food)
        self.energy = self.energy + 30

    
    def reproduce(self):
        self.energy -= 30
        return [self.mutate()]