import pygame
import os

class ResourceManager:
    _images = {}
    _sounds = {}
    _fonts = {}

    @staticmethod
    def get_image(path):
        if path not in ResourceManager._images:
            if os.path.exists(path):
                try:
                    ResourceManager._images[path] = pygame.image.load(path).convert_alpha()
                except Exception as e:
                    print(f"Error loading image {path}: {e}")
                    ResourceManager._images[path] = ResourceManager._create_placeholder_image()
            else:
                print(f"Image not found: {path}, using placeholder.")
                ResourceManager._images[path] = ResourceManager._create_placeholder_image()
        return ResourceManager._images[path]

    @staticmethod
    def _create_placeholder_image(width=32, height=32, color=(255, 0, 255)):
        surface = pygame.Surface((width, height))
        surface.fill(color)
        return surface

    @staticmethod
    def get_sound(path):
        if path not in ResourceManager._sounds:
            if os.path.exists(path):
                try:
                    ResourceManager._sounds[path] = pygame.mixer.Sound(path)
                except Exception as e:
                    print(f"Error loading sound {path}: {e}")
                    ResourceManager._sounds[path] = None
            else:
                print(f"Sound not found: {path}")
                ResourceManager._sounds[path] = None
        return ResourceManager._sounds[path]
