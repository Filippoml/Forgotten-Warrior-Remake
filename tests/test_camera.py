import unittest
import pygame
from classes.camera import Camera
from settings import Settings

class TestCamera(unittest.TestCase):
    def setUp(self):
        pygame.init()
        # Mock screen dimensions in settings if needed, but they are constants

    def test_camera_init(self):
        camera = Camera(2000, 1000)
        self.assertEqual(camera.width, 2000)
        self.assertEqual(camera.height, 1000)

    def test_camera_update(self):
        camera = Camera(2000, 1000)
        target = pygame.sprite.Sprite()
        target.rect = pygame.Rect(100, 100, 32, 32)

        # Initial update
        camera.update(target)
        # Check if camera moved to center target (within bounds)
        # Center of screen is 400, 300. Target is at 100, 100.
        # Camera should try to center target.
        # But limited by 0,0.
        self.assertEqual(camera.camera.topleft, (0, 0))

        # Move target far right
        target.rect.x = 1500
        camera.update(target)
        # Camera should shift left (negative x)
        self.assertLess(camera.camera.x, 0)

if __name__ == '__main__':
    unittest.main()
