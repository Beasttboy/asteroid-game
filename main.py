import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroids import Asteroids
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    ## groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = updatable, drawable

    Asteroids.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    asteroid_field = AsteroidField()

    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)

    print("Starting Asteroids with pygame version: 2.6.1")
    print('Screen width:', SCREEN_WIDTH)
    print('Screen height:',  SCREEN_HEIGHT)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 return
        log_state()
        screen.fill("black")
        for drawables in drawable:
            drawables.draw(screen)
        # drawable.draw(screen)
        updatable.update(dt)
        player.shot_cooldown -= dt    # decrease cooldown timer

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("GAME OVER!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()       ## split the asteroid into smaller ones or kill it if small
        pygame.display.flip()
        time_passed = clock.tick(60)
        dt = time_passed/1000
        #print(dt)

if __name__ == "__main__":
    main()
