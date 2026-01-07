from classes.game_object import GameObject
from classes.tile import Tile
from classes.player import Player
from classes.camera import Camera
from classes.enemies import Swordman, Wizard
from settings import Settings
import pytmx
import pygame

class Level(GameObject):
    def __init__(self, level_index, game_ref):
        super().__init__(0, 0)
        self.game = game_ref
        self.tiles = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.player = None
        self.camera = None
        self.map_width = 0
        self.map_height = 0
        self.load_level(level_index)

    def load_level(self, index):
        filename = f"data/levels/level{index}.tmx"
        try:
            tmx_data = pytmx.load_pygame(filename, pixelalpha=True)
        except Exception as e:
            print(f"Could not load {filename}: {e}, creating empty level.")
            self._create_dummy_level()
            return

        self.map_width = tmx_data.width * tmx_data.tilewidth
        self.map_height = tmx_data.height * tmx_data.tileheight

        # Load tiles
        for layer in tmx_data.visible_layers:
            if hasattr(layer, 'data'):
                for x, y, gid in layer:
                    tile_image = tmx_data.get_tile_image_by_gid(gid)
                    if tile_image:
                        tile = pygame.sprite.Sprite()
                        tile.image = tile_image
                        tile.rect = tile.image.get_rect()
                        tile.rect.x = x * tmx_data.tilewidth
                        tile.rect.y = y * tmx_data.tileheight

                        self.tiles.add(tile)
                        self.all_sprites.add(tile)

        # Placeholder for object loading
        # In a real scenario, we parse tmx_data.objects
        # For now, spawn some dummy enemies
        self._spawn_enemies()

        # Determine player start (default center if not found)
        self.player = Player(100, 100)
        self.all_sprites.add(self.player)

        self.camera = Camera(self.map_width, self.map_height)

    def _spawn_enemies(self):
        enemy1 = Swordman(300, 400)
        enemy2 = Wizard(600, 400)
        self.enemies.add(enemy1)
        self.enemies.add(enemy2)
        self.all_sprites.add(enemy1)
        self.all_sprites.add(enemy2)

    def _create_dummy_level(self):
        self.map_width = 2000
        self.map_height = 800

        # Create a floor
        for i in range(0, 2000, 32):
            tile = pygame.sprite.Sprite()
            tile.image = pygame.Surface((32, 32))
            tile.image.fill(Settings.GREEN)
            tile.rect = tile.image.get_rect()
            tile.rect.x = i
            tile.rect.y = 550
            self.tiles.add(tile)
            self.all_sprites.add(tile)

        self.player = Player(100, 400)
        self.all_sprites.add(self.player)
        self._spawn_enemies()
        self.camera = Camera(self.map_width, self.map_height)

    def update(self):
        self.player.update()
        self.enemies.update()
        self.check_collisions()
        self.camera.update(self.player)

    def check_collisions(self):
        # Player vs Tiles (X axis)
        self.player.x += self.player.vx
        self.player.rect.x = round(self.player.x)
        hits_x = pygame.sprite.spritecollide(self.player, self.tiles, False)
        for tile in hits_x:
            if self.player.vx > 0:
                self.player.rect.right = tile.rect.left
                self.player.x = self.player.rect.x
            elif self.player.vx < 0:
                self.player.rect.left = tile.rect.right
                self.player.x = self.player.rect.x

        # Player vs Tiles (Y axis)
        self.player.y += self.player.vy
        self.player.rect.y = round(self.player.y)
        self.player.grounded = False
        hits_y = pygame.sprite.spritecollide(self.player, self.tiles, False)
        for tile in hits_y:
            if self.player.vy > 0:
                self.player.rect.bottom = tile.rect.top
                self.player.y = self.player.rect.y
                self.player.vy = 0
                self.player.grounded = True
            elif self.player.vy < 0:
                self.player.rect.top = tile.rect.bottom
                self.player.y = self.player.rect.y
                self.player.vy = 0

        # Enemies vs Tiles (Simple gravity)
        for enemy in self.enemies:
            enemy.y += enemy.vy
            enemy.rect.y = round(enemy.y)
            hits = pygame.sprite.spritecollide(enemy, self.tiles, False)
            for tile in hits:
                 if enemy.vy > 0:
                    enemy.rect.bottom = tile.rect.top
                    enemy.y = enemy.rect.y
                    enemy.vy = 0

        # Weapon vs Enemies
        if self.player.weapon.visible:
            # Manually check collision for weapon since it's not in a group yet or managed differently
            # Ideally we add weapon to a group.
            # But let's check it directly against enemies group
             hits = pygame.sprite.spritecollide(self.player.weapon, self.enemies, False)
             for enemy in hits:
                 enemy.take_damage(self.player.weapon.damage)
                 print(f"Enemy hit! HP: {enemy.life_points}")


    def draw(self, surface):
        for sprite in self.all_sprites:
            surface.blit(sprite.image, self.camera.apply(sprite))

        # Draw weapon separately if not in all_sprites
        if self.player.weapon.visible:
             surface.blit(self.player.weapon.image, self.camera.apply(self.player.weapon))
