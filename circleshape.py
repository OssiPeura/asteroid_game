import pygame
from player import *
from circleshape import *
from constants import *
# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pass
        # must override
        #pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)

    def update(self, dt):
        pass
        # must override
        #Player.update
    def collides_with(self,other):
        distance=self.position.distance_to(other.position)
        return (self.radius+other.radius)>distance       