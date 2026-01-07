import unittest
import pygame
from classes.game_object import GameObject
from classes.physics_object import PhysicsObject
from classes.player import Player

class TestGameObject(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.display = pygame.display.set_mode((1, 1))

    def test_initialization(self):
        obj = GameObject(10, 20)
        self.assertEqual(obj.x, 10)
        self.assertEqual(obj.y, 20)
        self.assertEqual(obj.children, [])

    def test_add_remove_child(self):
        parent = GameObject(0, 0)
        child = GameObject(0, 0)
        parent.add_child(child)
        self.assertIn(child, parent.children)
        self.assertEqual(child.parent, parent)

        parent.remove_child(child)
        self.assertNotIn(child, parent.children)
        self.assertIsNone(child.parent)

class TestPhysicsObject(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.display = pygame.display.set_mode((1, 1))

    def test_gravity(self):
        obj = PhysicsObject(0, 0)
        initial_vy = obj.vy
        obj.update()
        self.assertGreater(obj.vy, initial_vy) # Gravity should increase downward velocity

class TestPlayer(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.display = pygame.display.set_mode((1, 1))

    def test_player_stats(self):
        player = Player(0, 0)
        self.assertEqual(player.life_points, 100)
        self.assertEqual(player.mana_points, 100)

if __name__ == '__main__':
    unittest.main()
