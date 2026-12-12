import pygame

class Enemy:
    def __init__(self, position):
        self.position = list(position)  # Make it mutable [x, y]
        
        # Create a Pygame Rect for positioning, drawing, and future collisions!
        self.image = pygame.Surface((32, 32))
        self.image.fill((0, 0, 255))  # Blue color for the enemy
        self.rect = self.image.get_rect(topleft=position)

    def draw(self, surface, camera):
        """Draws the enemy adjusted by the camera position"""
        surface.blit(self.image, camera.apply(self.rect))