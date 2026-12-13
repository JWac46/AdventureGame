
import pygame

input_mapping = {
    'up': pygame.K_w,
    'down': pygame.K_s,
    'left': pygame.K_a,
    'right': pygame.K_d
}

class Player:
    def __init__(self, name, position, animations=None):
        self.name = name
        self.position = list(position)

        # Load animations
        self.animations = animations

        # Animation settings
        self.direction = "down"
        self.current_frame = 0
        self.animation_timer = 0
        self.animation_speed = 150
        self.is_moving = False


        # Default image size (16x24 sprite scaled 2x)
        if self.animations:
            self.image = self.animations[self.direction][0]
        else:
            self.image = pygame.Surface((16, 24), pygame.SRCALPHA)

        self.sprite_rect = self.image.get_rect(topleft=position)
        
        self.rect = pygame.Rect(position[0], position[1], 32, 40)  # Adjusted hitbox

    def update_animation(self, delta_time):
        if not self.animations:
            return

        # Reset to idle frame when standing still
        if not self.is_moving:
            self.current_frame = 0
            self.animation_timer = 0
        else:
            self.animation_timer += delta_time

            if self.animation_timer >= self.animation_speed:
                self.current_frame = (
                    self.current_frame + 1
                ) % len(self.animations[self.direction])

                self.animation_timer = 0

        # Update displayed sprite
        self.image = self.animations[self.direction][self.current_frame]
        self.sprite_rect.topleft = (
                self.rect.x - 4,
                self.rect.y - 30
                )

    def draw(self, surface, camera):
        screen_rect = camera.apply(self.sprite_rect)
        surface.blit(self.image, (screen_rect.x+4, screen_rect.y+20))
        pygame.draw.rect(surface, (0, 255, 0), camera.apply(self.rect), 1)

    def move(self, dx, dy, pressed_keys, collision_rects):
        move_x = (
            pressed_keys[input_mapping['right']] * dx
            - pressed_keys[input_mapping['left']] * dx
        )

        move_y = (
            pressed_keys[input_mapping['down']] * dy
            - pressed_keys[input_mapping['up']] * dy
        )

        # Determine direction based on input
        if move_x != 0 or move_y != 0:

            if move_x > 0 and move_y < 0:
                self.direction = "up_right"

            elif move_x < 0 and move_y < 0:
                self.direction = "up_left"

            elif move_x > 0 and move_y > 0:
                self.direction = "down_right"

            elif move_x < 0 and move_y > 0:
                self.direction = "down_left"

            elif move_x > 0:
                self.direction = "right"

            elif move_x < 0:
                self.direction = "left"

            elif move_y < 0:
                self.direction = "up"

            elif move_y > 0:
                self.direction = "down"

        # Horizontal movement and collisions
        old_position = self.rect.topleft

        self.rect.x += move_x

        for wall in collision_rects:
            if self.rect.colliderect(wall):
                if move_x > 0:
                    self.rect.right = wall.left
                elif move_x < 0:
                    self.rect.left = wall.right

        # Vertical movement and collisions
        self.rect.y += move_y

        for wall in collision_rects:
            if self.rect.colliderect(wall):
                if move_y > 0:
                    self.rect.bottom = wall.top
                elif move_y < 0:
                    self.rect.top = wall.bottom

        # Only animate if the player actually moved
        self.is_moving = self.rect.topleft != old_position

        self.position[:] = self.rect.topleft

        
