import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            (255, 255, 255),
            (int(self.position.x), int(self.position.y)),
            int(self.radius),
            2,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()

        random_angle = random.uniform(20, 50)
        new_ang1 = self.velocity.rotate(random_angle)
        new_ang2 = self.velocity.rotate(0 - random_angle)
        self.radius -= ASTEROID_MIN_RADIUS

        new_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
        self.velocity = new_ang1 * 1.2
        new_asteroid.velocity = new_ang2 * 1.2
