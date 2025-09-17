import sys
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shoot import *
import pygame

def main():
    pygame.get_init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    
    clock = pygame.time.Clock()
    dt = 0

    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    
    group_updatable = pygame.sprite.Group()
    group_drawable = pygame.sprite.Group()  
    asteroids = pygame.sprite.Group()
    shoot = pygame.sprite.Group()    

    Player.containers = (group_updatable, group_drawable)
    Asteroid.containers = (asteroids,group_drawable, group_updatable)
    AsteroidField.containers = (group_updatable)
    Shoot.containers = ( shoot,group_drawable, group_updatable)

    player = Player(x,y,PLAYER_RADIUS)
    asteroidfield = AsteroidField()

    

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        
        group_updatable.update(dt)

        for i in asteroids:
            for bullet in shoot:
                if i.collision(bullet):
                    i.split()
                    bullet.kill()

        

        for i in asteroids:
            if i.collision(player):
                sys.exit("Game over!")
        
        for thing in group_drawable:
            thing.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) /1000
                
        

if __name__ == "__main__":
    main()
 