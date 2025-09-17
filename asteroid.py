from circleshape import *
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen, ):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        random_angle = random.uniform(20,50)
        
        poz_angle = pygame.math.Vector2.rotate(self.velocity, random_angle)
        neg_angle = pygame.math.Vector2.rotate(self.velocity,-random_angle)
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        poz_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        neg_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

        poz_asteroid.velocity = pygame.Vector2(poz_angle * 1.2)
        neg_asteroid.velocity = pygame.Vector2(neg_angle * 1.2)