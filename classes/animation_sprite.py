import pygame
from classes.game_object import GameObject
from resource_manager import ResourceManager

class AnimationSprite(GameObject):
    def __init__(self, image_path, cols, rows, x=0, y=0):
        super().__init__(x, y)
        self.sheet = ResourceManager.get_image(image_path)
        self.cols = cols
        self.rows = rows
        self.frames = []
        self.current_frame_index = 0
        self.mirror_x = False

        self.rect.width = self.sheet.get_width() // cols
        self.rect.height = self.sheet.get_height() // rows
        self.width = self.rect.width
        self.height = self.rect.height

        self.animation_speed = 0.2
        self.frame_accumulator = 0.0

        self._load_frames()
        self.image = self.frames[0]

    def _load_frames(self):
        for row in range(self.rows):
            for col in range(self.cols):
                frame_rect = pygame.Rect(
                    col * self.width,
                    row * self.height,
                    self.width,
                    self.height
                )
                try:
                    frame = self.sheet.subsurface(frame_rect)
                    self.frames.append(frame)
                except ValueError:
                    # Handle cases where the sheet size isn't perfectly divisible
                    pass

    def set_current_frame(self, index):
        if 0 <= index < len(self.frames):
            self.current_frame_index = index
            self._update_image()

    def update(self):
        self.frame_accumulator += self.animation_speed
        if self.frame_accumulator >= 1.0:
            self.frame_accumulator = 0
            self.next_frame()

    def next_frame(self):
        self.current_frame_index = (self.current_frame_index + 1) % len(self.frames)
        self._update_image()

    def mirror(self, mirror_x, mirror_y):
        self.mirror_x = mirror_x
        # In a real implementation we'd flip the image here or during draw
        self._update_image()

    def _update_image(self):
        self.image = self.frames[self.current_frame_index]
        if self.mirror_x:
            self.image = pygame.transform.flip(self.image, True, False)
