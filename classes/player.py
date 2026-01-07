from classes.animation_sprite import AnimationSprite
from classes.physics_object import PhysicsObject
from classes.weapon import Weapon
from settings import Settings
import pygame

class Player(PhysicsObject):
    def __init__(self, x, y):
        super().__init__(x, y, "data/sprites/player.png")
        self.anim_sprite = AnimationSprite("data/sprites/player.png", 2, 8, x, y)
        self.image = self.anim_sprite.image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.speed = 3
        self.jump_force = -12
        self.life_points = 100
        self.mana_points = 100
        self.coins = 0

        self.weapon = Weapon()
        self.weapon.set_weapon(1) # Default sword

        self.state = "IDLE"
        self.facing_right = True

        # Add weapon to a group if we wanted independent drawing,
        # but here we manage it manually in draw or update

    def update(self):
        self.handle_input()
        super().update()
        self.anim_sprite.x = self.x
        self.anim_sprite.y = self.y
        self.anim_sprite.update()
        self.image = self.anim_sprite.image

        if self.weapon.visible:
            # Weapon update is relative or absolute?
            # In our Weapon class, it handles its own movement relative to start pos.
            # We just need to ensure start_pos tracks player if we want it to move WITH player,
            # but boomerang usually flies out independently.
            self.weapon.update()

    def handle_input(self):
        keys = pygame.key.get_pressed()

        self.vx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.speed
            self.facing_right = False
            self.anim_sprite.mirror(True, False)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.speed
            self.facing_right = True
            self.anim_sprite.mirror(False, False)

        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.grounded:
            self.vy = self.jump_force
            self.grounded = False

        # Attack
        if pygame.mouse.get_pressed()[0]:
            if not self.weapon.visible:
                # Trigger attack
                start_x = self.x + (self.width if self.facing_right else -self.width)
                self.weapon.y = self.y + 10 # Adjust height
                self.weapon.set_visible(True, not self.facing_right, start_x)

    def draw(self, surface):
        # We can't easily draw here because of Camera.
        # The Level loop draws all sprites.
        # We need to make sure Weapon is added to Level.all_sprites if we want it drawn by camera.
        pass
