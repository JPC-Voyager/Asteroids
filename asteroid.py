import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self): # Implementation for splitting the asteroid
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        angle = random.uniform(20, 50) #generates a random angle between 20 and 50 degrees
        new_velocity_1 = self.velocity.rotate(angle)
        new_velocity_2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius) # create the first of  two new asteroids with the same position as the original asteroid but with a smaller radius
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius) #create the second of two new asteroids with the same position as the original asteroid but with a smaller radius 

        asteroid1.velocity = new_velocity_1 * 1.2 #first one is going to be faster than the second one
        asteroid2.velocity = new_velocity_2 * 1.2 #second one is going to be slower than the first one

