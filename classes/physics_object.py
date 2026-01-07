from classes.game_object import GameObject
from settings import Settings
import pygame

class PhysicsObject(GameObject):
    def __init__(self, x, y, image_path=None):
        super().__init__(x, y, image_path)
        self.vx = 0
        self.vy = 0
        self.gravity = Settings.GRAVITY
        self.grounded = False

    def update(self):
        # Apply Gravity
        self.vy += self.gravity

        # NOTE: We do not apply velocity to position here.
        # Position integration is handled by Level.check_collisions for split-axis physics (Player)
        # or manually by the subclass (Enemy).
        super().update()
