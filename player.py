import pygame
from constants import PLAYER_RADIUS as player_radius, LINE_WIDTH as line_width, PLAYER_SHOOT_SPEED, PLAYER_TURN_SPEED, PLAYER_SHOT_COOLDOWN_SECONDS
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x,y, player_radius = player_radius):
        super().__init__(x,y, player_radius)
        self.rotation = 0
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        # must override
        pygame.draw.polygon(screen, "white", self.triangle(), line_width)
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def shoot(self):
        if self.shot_cooldown >0:
            return
        Shot(self.position.x, self.position.y, velocity=pygame.Vector2(0, 1).rotate(self.rotation)*PLAYER_SHOOT_SPEED)
        self.shot_cooldown = PLAYER_SHOT_COOLDOWN_SECONDS


    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            # rotate left
            self.rotate(-dt)
        if keys[pygame.K_d]:
            # rotate right
            self.rotate(dt)
        if keys[pygame.K_w]:
            # rotate up
            self.move(dt)
        if keys[pygame.K_s]:
            # rotate down
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_TURN_SPEED * dt
        self.position += rotated_with_speed_vector