# 药水系统定义

from dataclasses import dataclass
from typing import Tuple, List
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE, PINK, CYAN, WHITE,
    BROWN, GOLD, VIOLET, TEAL
)


@dataclass
class Potion:
    """药水类"""
    id: str
    name: str
    description: str
    color: Tuple[int, int, int]
    value: int  # 基础价格
    rarity: str  # "common", "uncommon", "rare", "epic", "legendary"
    effect: str  # 效果描述
    required_heat: int  # 最佳火候 (0-100)
    required_stirs: int  # 最佳搅拌次数
    heat_tolerance: int = 15  # 火候允许偏差
    stir_tolerance: int = 2  # 搅拌允许偏差
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if isinstance(other, Potion):
            return self.id == other.id
        return False


# 定义所有药水
POTIONS = {
    # 基础治疗药水
    "healing_potion": Potion(
        id="healing_potion",
        name="Healing Potion",
        description="Restores minor health",
        color=RED,
        value=15,
        rarity="common",
        effect="Restores 20 HP",
        required_heat=60,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_healing_potion": Potion(
        id="greater_healing_potion",
        name="Greater Healing Potion",
        description="Restores significant health",
        color=(220, 20, 60),
        value=40,
        rarity="uncommon",
        effect="Restores 50 HP",
        required_heat=70,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "super_healing_potion": Potion(
        id="super_healing_potion",
        name="Super Healing Potion",
        description="Restores massive health",
        color=(255, 50, 50),
        value=100,
        rarity="rare",
        effect="Restores 100 HP",
        required_heat=80,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 力量药水
    "strength_potion": Potion(
        id="strength_potion",
        name="Strength Potion",
        description="Increases physical power",
        color=ORANGE,
        value=20,
        rarity="uncommon",
        effect="+5 Strength for 1 hour",
        required_heat=75,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_strength_potion": Potion(
        id="greater_strength_potion",
        name="Greater Strength Potion",
        description="Greatly increases physical power",
        color=(255, 140, 0),
        value=60,
        rarity="rare",
        effect="+10 Strength for 2 hours",
        required_heat=85,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 速度药水
    "speed_potion": Potion(
        id="speed_potion",
        name="Speed Potion",
        description="Increases movement speed",
        color=CYAN,
        value=18,
        rarity="uncommon",
        effect="+20% movement speed for 1 hour",
        required_heat=55,
        required_stirs=5,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_speed_potion": Potion(
        id="greater_speed_potion",
        name="Greater Speed Potion",
        description="Greatly increases movement speed",
        color=(0, 191, 255),
        value=50,
        rarity="rare",
        effect="+40% movement speed for 2 hours",
        required_heat=50,
        required_stirs=6,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    "haste_potion": Potion(
        id="haste_potion",
        name="Haste Potion",
        description="Maximizes movement and attack speed",
        color=(0, 255, 255),
        value=90,
        rarity="epic",
        effect="+60% speed, all actions faster",
        required_heat=45,
        required_stirs=8,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 隐身药水
    "invisibility_potion": Potion(
        id="invisibility_potion",
        name="Invisibility Potion",
        description="Makes the drinker invisible",
        color=PURPLE,
        value=25,
        rarity="rare",
        effect="Invisible for 30 seconds",
        required_heat=40,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "greater_invisibility_potion": Potion(
        id="greater_invisibility_potion",
        name="Greater Invisibility Potion",
        description="Extended invisibility",
        color=VIOLET,
        value=80,
        rarity="epic",
        effect="Invisible for 2 minutes",
        required_heat=35,
        required_stirs=7,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 火焰抗性
    "fire_resistance_potion": Potion(
        id="fire_resistance_potion",
        name="Fire Resistance Potion",
        description="Protects from fire damage",
        color=BLUE,
        value=22,
        rarity="uncommon",
        effect="50% fire resistance for 1 hour",
        required_heat=80,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_fire_resistance": Potion(
        id="greater_fire_resistance",
        name="Greater Fire Resistance",
        description="Maximum fire protection",
        color=(30, 144, 255),
        value=65,
        rarity="rare",
        effect="Immune to fire for 30 minutes",
        required_heat=90,
        required_stirs=4,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 魔法能量
    "mana_potion": Potion(
        id="mana_potion",
        name="Mana Potion",
        description="Restores magical energy",
        color=BLUE,
        value=25,
        rarity="uncommon",
        effect="Restores 50 MP",
        required_heat=50,
        required_stirs=5,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    "greater_mana_potion": Potion(
        id="greater_mana_potion",
        name="Greater Mana Potion",
        description="Restores significant magical energy",
        color=(65, 105, 225),
        value=55,
        rarity="rare",
        effect="Restores 100 MP",
        required_heat=55,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "super_mana_potion": Potion(
        id="super_mana_potion",
        name="Super Mana Potion",
        description="Fully restores magical energy",
        color=(100, 149, 237),
        value=120,
        rarity="epic",
        effect="Restores all MP",
        required_heat=60,
        required_stirs=7,
        heat_tolerance=8,
        stir_tolerance=1
    ),
    
    # 水下呼吸
    "water_breathing_potion": Potion(
        id="water_breathing_potion",
        name="Water Breathing Potion",
        description="Breathe underwater",
        color=TEAL,
        value=28,
        rarity="uncommon",
        effect="Breathe underwater for 5 minutes",
        required_heat=35,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_water_breathing": Potion(
        id="greater_water_breathing",
        name="Greater Water Breathing",
        description="Extended underwater breathing",
        color=(0, 128, 128),
        value=70,
        rarity="rare",
        effect="Breathe underwater for 30 minutes",
        required_heat=30,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 夜视药水
    "night_vision_potion": Potion(
        id="night_vision_potion",
        name="Night Vision Potion",
        description="See in the dark",
        color=GREEN,
        value=20,
        rarity="uncommon",
        effect="See in darkness for 10 minutes",
        required_heat=45,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_night_vision": Potion(
        id="greater_night_vision",
        name="Greater Night Vision",
        description="Enhanced dark vision",
        color=(34, 139, 34),
        value=50,
        rarity="rare",
        effect="Perfect vision in darkness for 1 hour",
        required_heat=50,
        required_stirs=4,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    
    # 幸运药水
    "luck_potion": Potion(
        id="luck_potion",
        name="Luck Potion",
        description="Increases luck",
        color=GOLD,
        value=35,
        rarity="rare",
        effect="+15% luck for 1 hour",
        required_heat=65,
        required_stirs=7,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "minor_luck_potion": Potion(
        id="minor_luck_potion",
        name="Minor Luck Potion",
        description="Slightly increases luck",
        color=(255, 223, 0),
        value=15,
        rarity="common",
        effect="+5% luck for 30 minutes",
        required_heat=70,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    
    # 特殊药水
    "confusion_potion": Potion(
        id="confusion_potion",
        name="Confusion Potion",
        description="Causes disorientation",
        color=PINK,
        value=18,
        rarity="uncommon",
        effect="Confuses target for 10 seconds",
        required_heat=55,
        required_stirs=5,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "venom_potion": Potion(
        id="venom_potion",
        name="Venom Potion",
        description="A deadly poison",
        color=BROWN,
        value=40,
        rarity="rare",
        effect="Deals 10 damage per second for 5 seconds",
        required_heat=85,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "fire_bottle": Potion(
        id="fire_bottle",
        name="Fire Bottle",
        description="Explodes on impact",
        color=YELLOW,
        value=30,
        rarity="uncommon",
        effect="Creates a small fire explosion",
        required_heat=95,
        required_stirs=2,
        heat_tolerance=5,
        stir_tolerance=1
    ),
}


def get_potion(potion_id: str) -> Potion:
    """根据ID获取药水"""
    return POTIONS.get(potion_id)


def get_all_potions() -> List[Potion]:
    """获取所有药水"""
    return list(POTIONS.values())


def calculate_potion_quality(potion: Potion, actual_heat: int, actual_stirs: int) -> float:
    """
    计算药水品质 (0.0 - 1.0)
    根据火候和搅拌次数与最佳值的接近程度
    """
    heat_diff = abs(actual_heat - potion.required_heat)
    stir_diff = abs(actual_stirs - potion.required_stirs)
    
    # 计算火候品质
    if heat_diff <= potion.heat_tolerance:
        heat_quality = 1.0 - (heat_diff / (potion.heat_tolerance * 2))
    else:
        heat_quality = max(0.0, 1.0 - (heat_diff / 50.0))
    
    # 计算搅拌品质
    if stir_diff <= potion.stir_tolerance:
        stir_quality = 1.0 - (stir_diff / (potion.stir_tolerance + 1))
    else:
        stir_quality = max(0.0, 1.0 - (stir_diff / 5.0))
    
    # 综合品质
    quality = (heat_quality * 0.6) + (stir_quality * 0.4)
    return max(0.0, min(1.0, quality))


def get_quality_level(quality: float) -> str:
    """根据品质值获取品质等级"""
    if quality >= 0.9:
        return "Perfect"
    elif quality >= 0.7:
        return "Excellent"
    elif quality >= 0.5:
        return "Good"
    elif quality >= 0.3:
        return "Fair"
    else:
        return "Poor"


def calculate_final_value(potion: Potion, quality: float) -> int:
    """根据品质计算最终售价"""
    base_value = potion.value
    
    if quality >= 0.9:
        return int(base_value * 1.5)
    elif quality >= 0.7:
        return int(base_value * 1.2)
    elif quality >= 0.5:
        return int(base_value * 1.0)
    elif quality >= 0.3:
        return int(base_value * 0.7)
    else:
        return int(base_value * 0.4)
