from classes.animation_sprite import AnimationSprite
import xml.etree.ElementTree as ET
import pygame

class Weapon(AnimationSprite):
    def __init__(self):
        super().__init__("data/sprites/weapons.png", 5, 1)
        self.y = 15
        self.visible = False
        self.damage = 20
        self.range = 200 # Increased range for boomerang
        self.vx = 5
        self.start_x = 0
        self.returning = False
        self.current_weapon_index = 0
        self.owner_facing_right = True

    def set_visible(self, visible, mirrored, offset_x):
        if visible and not self.visible: # Just activated
            self.visible = True
            self.mirror(mirrored, False)
            self.owner_facing_right = not mirrored
            self.returning = False
            self.x = offset_x # Start pos
            self.start_x = self.x
            self.vx = 5 if self.owner_facing_right else -5
        elif not visible:
            self.visible = False

    def set_weapon(self, weapon_number):
        self.current_weapon_index = weapon_number
        self.set_current_frame(weapon_number)

        if weapon_number > 0:
            self._load_stats_from_xml(weapon_number)

    def _load_stats_from_xml(self, weapon_number):
        try:
            tree = ET.parse("data/Items.xml")
            root = tree.getroot()
            items = root.findall("Item")
            if 0 <= weapon_number - 1 < len(items):
                item = items[weapon_number - 1]
                self.damage = int(item.find("Damage").text)
                self.range = int(item.find("Range").text) * 10 # Scale up for pixels
        except Exception as e:
            print(f"Error loading weapon stats: {e}")

    def update(self):
        if self.visible:
            self.x += self.vx
            self.rect.x = round(self.x) # Update rect for collision if we checked it

            dist = abs(self.x - self.start_x)

            if not self.returning:
                if dist >= self.range:
                    self.returning = True
                    self.vx = -self.vx # Reverse
            else:
                # Check if returned to start (approx)
                if (self.vx > 0 and self.x >= self.start_x) or (self.vx < 0 and self.x <= self.start_x):
                    self.visible = False
                    self.returning = False
