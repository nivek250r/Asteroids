import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # We will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(x, y)
        self.radius = radius

    def draw(self, screen):
        # Must override
        pass

    def update(self, dt):
        # Must override
        pass

    def collides_with(self, other):
        return pygame.Vector2.distance_to(self.position, other.position) <= self.radius + other.radius