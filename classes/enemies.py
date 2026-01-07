from classes.animation_sprite import AnimationSprite
from classes.physics_object import PhysicsObject
from settings import Settings

class Enemy(PhysicsObject):
    def __init__(self, x, y, image_path, life_points):
        super().__init__(x, y, image_path)
        self.life_points = life_points
        self.anim_sprite = AnimationSprite(image_path, 5, 1, x, y)
        self.image = self.anim_sprite.image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.walk_speed = 1
        self.direction = 1 # 1 right, -1 left
        self.move_counter = 0
        self.move_limit = 100

    def update(self):
        # Basic AI: Patrol
        self.vx = self.walk_speed * self.direction
        self.move_counter += 1
        if self.move_counter >= self.move_limit:
            self.direction *= -1
            self.move_counter = 0
            # Flip sprite
            self.anim_sprite.mirror(self.direction < 0, False)

        super().update() # Applies Gravity to vy

        # Manually move X since Level only handles Y for enemies
        self.x += self.vx
        self.rect.x = round(self.x)

        # Sync animation sprite
        self.anim_sprite.x = self.x
        self.anim_sprite.y = self.y
        self.anim_sprite.update()
        self.image = self.anim_sprite.image

    def take_damage(self, amount):
        self.life_points -= amount
        if self.life_points <= 0:
            self.destroy()

class Swordman(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, "data/animation_sprites/swordman.png", 50)

class Wizard(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, "data/animation_sprites/wizard.png", 40)
