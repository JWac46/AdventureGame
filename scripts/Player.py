import pygame

input_mapping = {
    'up': pygame.K_w,
    'down': pygame.K_s,
    'left': pygame.K_a,
    'right': pygame.K_d
}

class Player:
    def __init__(self, name, position):
        self.name = name
        self.position = list(position)  # Make it mutable [x, y]
        
        # Create a Pygame Rect for positioning, drawing, and future collisions!
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))  # Red color for the player
        self.rect = self.image.get_rect(topleft=position)

    def draw(self, surface, camera):
        """Draws the player adjusted by the camera position"""
        # camera.apply(self.rect) handles rectangles perfectly!
        surface.blit(self.image, camera.apply(self.rect))
         
    def move(self, dx, dy, pressed_keys, collision_rects):
        move_x = (
            pressed_keys[input_mapping['right']] * dx
            - pressed_keys[input_mapping['left']] * dx
        )
        move_y = (
            pressed_keys[input_mapping['down']] * dy
            - pressed_keys[input_mapping['up']] * dy
        )

        self.rect.x += move_x
        for wall in collision_rects:
            if self.rect.colliderect(wall):
                if move_x > 0:
                    self.rect.right = wall.left
                elif move_x < 0:
                    self.rect.left = wall.right

        self.rect.y += move_y
        for wall in collision_rects:
            if self.rect.colliderect(wall):
                if move_y > 0:
                    self.rect.bottom = wall.top
                elif move_y < 0:
                    self.rect.top = wall.bottom

        self.position[:] = self.rect.topleft