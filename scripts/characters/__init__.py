import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

sprite_sheet = pygame.image.load(
    "assets/Player Sprites.png"
)

FRAME_WIDTH = 16
FRAME_HEIGHT = 24

DIRECTIONS = [
    "up",
    "up_right",
    "right",
    "down_right",
    "down",
    "down_left",
    "left",
    "up_left"
]

CHARACTERS = {
    "white": 0,
    "blue": 1,
    "red": 2
}


def load_animations(character):
    animations = {}

    group_y = CHARACTERS[character] * 96

    for direction_index, direction in enumerate(DIRECTIONS):
        frames = []

        for frame in range(3):
            x = direction_index * FRAME_WIDTH
            y = group_y + 24 + (frame * FRAME_HEIGHT)

            image = pygame.Surface(
                (FRAME_WIDTH, FRAME_HEIGHT),
                pygame.SRCALPHA
            )

            image.blit(
                sprite_sheet,
                (0, 0),
                pygame.Rect(x, y, FRAME_WIDTH, FRAME_HEIGHT)
            )

            # Scale up without blurring pixel art
            image = pygame.transform.scale(
                image, (32, 48)
            )

            frames.append(image)

        animations[direction] = frames

    return animations