import pygame
import random
from circleshape import CircleShape
from logger import log_event

from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius < ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        rand_rotation = random.uniform(20, 50)
        rot_one = self.velocity.rotate(rand_rotation)
        rot_two = self.velocity.rotate(- rand_rotation)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        astr_kid_one = Asteroid(self.position[0], self.position[1], new_radius)
        astr_kid_two = Asteroid(self.position[0], self.position[1], new_radius)

        astr_kid_one.velocity = rot_one * 1.2
        astr_kid_two.velocity = rot_two * 1.2
