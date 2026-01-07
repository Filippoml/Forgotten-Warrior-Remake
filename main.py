import pygame
import sys
from settings import Settings
from classes.level import Level
from classes.menu import Menu
from classes.hud import HUD

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT))
        pygame.display.set_caption(Settings.TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.font = pygame.font.SysFont("Arial", 24)

        self.menu = Menu(self)
        self.in_menu = True

        self.current_level_index = 1
        self.level = None # Defer creation until start
        self.hud = None

    def start_game(self):
        self.level = Level(self.current_level_index, self)
        self.hud = HUD(self.level.player)
        self.in_menu = False

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(Settings.FPS)
        pygame.quit()
        sys.exit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        if self.in_menu:
            self.menu.update()
            if not self.menu.active:
                self.start_game()
        else:
            self.level.update()
            self.hud.update()

    def draw(self):
        if self.in_menu:
            self.menu.draw(self.screen)
        else:
            self.screen.fill(Settings.BLACK)
            self.level.draw(self.screen)
            self.hud.draw(self.screen)
        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()
