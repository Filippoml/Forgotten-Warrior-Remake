import pygame
from resource_manager import ResourceManager

class GameObject(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path=None):
        super().__init__()
        self.x = x
        self.y = y
        self.width = 0
        self.height = 0
        if image_path:
            self.image = ResourceManager.get_image(image_path)
            self.rect = self.image.get_rect()
            self.width = self.rect.width
            self.height = self.rect.height
        else:
            self.image = pygame.Surface((32, 32))
            self.image.fill((255, 255, 255))
            self.rect = self.image.get_rect()

        self.rect.topleft = (x, y)
        self.children = []
        self.parent = None
        self.visible = True

    def add_child(self, child):
        if child not in self.children:
            self.children.append(child)
            child.parent = self

    def remove_child(self, child):
        if child in self.children:
            self.children.remove(child)
            child.parent = None

    def update(self):
        # Update self
        pass
        # Children are updated by the main loop if they are added to sprite groups
        # But in GXPEngine, parent updates children.
        # Here we might need a composite update if we strictly follow that pattern,
        # or we rely on Pygame's Group.update() if we flatten the hierarchy for drawing/update.
        for child in self.children:
            child.update()

    def draw(self, surface):
        if self.visible:
            surface.blit(self.image, (self.x, self.y)) # This uses world coordinates, which might be wrong if children are relative.

            # If we want relative coordinates like GXPEngine:
            # The draw position should be parent.x + self.x
            # But standard Pygame sprites usually store world coordinates in self.rect

            # Let's stick to world coordinates in rect for now,
            # but if we want hierarchy, we need to calculate absolute position.

            for child in self.children:
                child.draw(surface)

    def set_xy(self, x, y):
        self.x = x
        self.y = y
        self.rect.topleft = (x, y)

    def destroy(self):
        self.kill()
        for child in self.children:
            child.destroy()
        self.children.clear()
