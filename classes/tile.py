from classes.animation_sprite import AnimationSprite
from resource_manager import ResourceManager
import pygame

class Tile(AnimationSprite):
    def __init__(self, tile_id, filename, cols, rows, x, y):
        super().__init__(filename, cols, rows, x, y)
        self.tile_id = tile_id
        # Set frame based on tile_id.
        # Note: tile_id usually comes from Tiled and might be global ID.
        # We assume the caller handles the mapping to local frame index.
        self.set_current_frame(0) # Logic to be refined based on how we parse Tiled data

    def get_id(self):
        return self.tile_id
