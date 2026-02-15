import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH as line_width

class Shot(CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x, y, radius=5)
        self.velocity = velocity

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, line_width)
    
    def update(self, dt):
        self.position += self.velocity * dt