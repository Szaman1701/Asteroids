import pygame
import sys
from constants import *
from player import *
from asteroidfield import AsteroidField
from asteroid import Asteroid


def main():
    pygame.init()
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()

    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT / 2) 
    asteroidfield = AsteroidField()

    while True:
        screen.fill((0,0,0), rect=None, special_flags=0)

        updatable.update(dt)
        

        for i in drawable:
            i.draw(screen)

        
            
        pygame.display.flip()

        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 return
        dt = clock.tick(60) / 1000

        for i in asteroids:
            if i.collisions(player):
                print("GAME OVER")
                sys.exit()
            
        for i in asteroids:
            for s in shots:
                if i.collisions(s):
                    i.split()
                    s.kill()

                

        

if __name__ == "__main__":
    main()
   
    