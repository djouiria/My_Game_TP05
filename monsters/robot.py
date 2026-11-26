import theme
from monster_profile import MonsterProfile
from monster_entrance import MonsterEntrance

from abilities.fire_attack import FireAttack


class Robot(MonsterProfile):
    """Fast, fragile monster that dodges a lot and shoots quickly."""

    level = 0
    health = 2
    speed = 3
    chase_speed = 5
    dodge_chance = 0.4
    fire_size = 16
    fire_speed = 3
    fire_interval = 900

    image = theme.resource("images", "monsters", "robot.png")
    scale = 0.09

    def make_entrance(self, screen_rect):
        return MonsterEntrance(self, screen_rect)

    def make_ability(self, screen):
        return FireAttack(self, screen)