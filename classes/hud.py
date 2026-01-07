import pygame
from resource_manager import ResourceManager
from settings import Settings

class HUD(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.player = player
        self.image = pygame.Surface((300, 100), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.topleft = (10, 10)
        self.font = pygame.font.Font(None, 24)

        # Load HUD assets if they existed
        # self.bg = ResourceManager.get_image("data/hud/hud_frame.png")

    def update(self):
        self.image.fill((0, 0, 0, 0)) # Clear

        # Draw Health
        health_text = self.font.render(f"Health: {self.player.life_points}", True, Settings.RED)
        self.image.blit(health_text, (10, 10))

        # Draw Mana
        mana_text = self.font.render(f"Mana: {self.player.mana_points}", True, Settings.BLUE)
        self.image.blit(mana_text, (10, 30))

        # Draw Coins
        coin_text = self.font.render(f"Coins: {self.player.coins}", True, Settings.WHITE)
        self.image.blit(coin_text, (10, 50))

    def draw(self, surface):
        surface.blit(self.image, self.rect)
