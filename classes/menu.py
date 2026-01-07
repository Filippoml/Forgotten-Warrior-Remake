import pygame
from settings import Settings

class Menu:
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.Font(None, 48)
        self.title_text = self.font.render("Game Programming Game", True, Settings.WHITE)
        self.start_text = self.font.render("Press SPACE to Start", True, Settings.WHITE)
        self.active = True

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            self.active = False

    def draw(self, surface):
        surface.fill(Settings.BLACK)
        title_rect = self.title_text.get_rect(center=(Settings.SCREEN_WIDTH // 2, 200))
        start_rect = self.start_text.get_rect(center=(Settings.SCREEN_WIDTH // 2, 300))
        surface.blit(self.title_text, title_rect)
        surface.blit(self.start_text, start_rect)
