import pygame

class Player:
    def __init__(self, x, y):
        # Player size
        self.width = 50
        self.height = 50

        # Position
        self.x = x
        self.y = y

        # Movement
        self.velocity_y = 0
        self.jump_strength = -15
        self.gravity = 0.8

        # Ground position
        self.ground_y = y

        # Player rectangle (used for position and collision)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        # Circle radius
        self.radius = self.width // 2

        # Player color
        self.color = (255, 0, 0)

    def jump(self):  
        # Makes the player jump.
        # Only allow jumping if the player is on the ground.

        if self.rect.y >= self.ground_y:
            self.velocity_y = self.jump_strength

    def apply_gravity(self):
        # Makes the player fall back down after jumping

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        # Prevent player from falling below ground
        if self.rect.y >= self.ground_y:
            self.rect.y = self.ground_y
            self.velocity_y = 0

    def draw(self, screen):
        """
        Draws the player on the screen.
        """

        pygame.draw.circle(
            screen,
            self.color,
            self.rect.center,
            self.radius
        )
