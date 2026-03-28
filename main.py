import pygame
import sys
from constants import *
from logger import log_state,log_event
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    #print("Starting Asteroids with pygame version: 2.6.1")
    #print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    #Groups
    asteroids=pygame.sprite.Group()
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    shots=pygame.sprite.Group()

    #Asteroid and its field
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field=AsteroidField()

    #Player
    Player.containers = (updatable,drawable)
    player=Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)
    
    #Shot
    Shot.containers = (shots,drawable,updatable)
    dt = 0
    
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for obj in updatable:
            obj.update(dt)
        screen.fill("black")
        for obj in asteroids:
            if obj.collides_with(player)==True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(obj):
                    log_event("asteroid_shot")
                    obj.split()
                    shot.kill()
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000



    
if __name__ == "__main__":
    main()
