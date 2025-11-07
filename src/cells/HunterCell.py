from cells.Cell import Cell


class HunterCell(Cell):
    def __init__(self, pos, color=(0, 200, 50)):
        super().__init__(pos, radius=5, color=(255, 0, 0), energy_consumption=10, speed=50)

    def update(self, dt, world):
        super().update(dt, world)
        # seek nearest prey
        prey = [c for c in list(world.cells) if not isinstance(c, HunterCell)]
        nearest = min(prey, key=lambda c: self.pos.distance_to(c.pos), default=None)
        if nearest and nearest is not self:
            if (nearest.pos - self.pos).length() < self.radius:
                self.eat(nearest, world)
            elif self.age > 1:
                direction = (nearest.pos - self.pos).normalize()
                self.vel = direction * self.speed


    def eat(self, prey:Cell, world):
        world.cells.remove(prey)
        self.energy = self.energy + 20

    def should_reproduce(self):
        return self.energy > 100
    
    def reproduce(self):
        self.energy /= 2
        return [self.mutate()]
    

