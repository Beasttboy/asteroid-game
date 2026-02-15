import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0
    print("Starting Asteroids with pygame version: 2.6.1")
    print('Screen width:', SCREEN_WIDTH)
    print('Screen height:',  SCREEN_HEIGHT)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 return
        log_state()
        screen.fill("black")
        pygame.display.flip()
        time_passed = clock.tick(60)
        dt = time_passed/1000
        #print(dt)

if __name__ == "__main__":
    main()
