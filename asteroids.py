import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH as line_width, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, line_width)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        pygame.Vector2()
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroids(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = self.velocity.rotate(random.uniform(20, 50)) * 1.2

        asteroid2 = Asteroids(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = self.velocity.rotate(-random.uniform(20, 50)) * 1.2

        

