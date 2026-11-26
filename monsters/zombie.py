import theme
from monster_profile import MonsterProfile
from monster_entrance import MonsterEntrance


class Zombie(MonsterProfile):
    """Slow monster with a lot of health."""

    level = 0
    health = 6
    speed = 2
    chase_speed = 3
    dodge_chance = 0.1

    image = theme.resource("images", "monsters", "zombie.png")
    scale = 0.3

    def make_entrance(self, screen_rect):
        return MonsterEntrance(self, screen_rect)