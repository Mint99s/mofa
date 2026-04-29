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
        name="治疗药水",
        description="恢复少量生命值",
        color=RED,
        value=15,
        rarity="common",
        effect="恢复20点生命值",
        required_heat=60,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_healing_potion": Potion(
        id="greater_healing_potion",
        name="强效治疗药水",
        description="恢复大量生命值",
        color=(220, 20, 60),
        value=40,
        rarity="uncommon",
        effect="恢复50点生命值",
        required_heat=70,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "super_healing_potion": Potion(
        id="super_healing_potion",
        name="超级治疗药水",
        description="恢复巨额生命值",
        color=(255, 50, 50),
        value=100,
        rarity="rare",
        effect="恢复100点生命值",
        required_heat=80,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 力量药水
    "strength_potion": Potion(
        id="strength_potion",
        name="力量药水",
        description="提升物理力量",
        color=ORANGE,
        value=20,
        rarity="uncommon",
        effect="+5力量，持续1小时",
        required_heat=75,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_strength_potion": Potion(
        id="greater_strength_potion",
        name="强效力量药水",
        description="大幅提升物理力量",
        color=(255, 140, 0),
        value=60,
        rarity="rare",
        effect="+10力量，持续2小时",
        required_heat=85,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 速度药水
    "speed_potion": Potion(
        id="speed_potion",
        name="速度药水",
        description="提升移动速度",
        color=CYAN,
        value=18,
        rarity="uncommon",
        effect="+20%移动速度，持续1小时",
        required_heat=55,
        required_stirs=5,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_speed_potion": Potion(
        id="greater_speed_potion",
        name="强效速度药水",
        description="大幅提升移动速度",
        color=(0, 191, 255),
        value=50,
        rarity="rare",
        effect="+40%移动速度，持续2小时",
        required_heat=50,
        required_stirs=6,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    "haste_potion": Potion(
        id="haste_potion",
        name="急速药水",
        description="最大化移动和攻击速度",
        color=(0, 255, 255),
        value=90,
        rarity="epic",
        effect="+60%速度，所有动作加速",
        required_heat=45,
        required_stirs=8,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 隐身药水
    "invisibility_potion": Potion(
        id="invisibility_potion",
        name="隐身药水",
        description="使饮用者隐身",
        color=PURPLE,
        value=25,
        rarity="rare",
        effect="隐身30秒",
        required_heat=40,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "greater_invisibility_potion": Potion(
        id="greater_invisibility_potion",
        name="强效隐身药水",
        description="延长隐身时间",
        color=VIOLET,
        value=80,
        rarity="epic",
        effect="隐身2分钟",
        required_heat=35,
        required_stirs=7,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 火焰抗性
    "fire_resistance_potion": Potion(
        id="fire_resistance_potion",
        name="火焰抗性药水",
        description="保护免受火焰伤害",
        color=BLUE,
        value=22,
        rarity="uncommon",
        effect="50%火焰抗性，持续1小时",
        required_heat=80,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_fire_resistance": Potion(
        id="greater_fire_resistance",
        name="强效火焰抗性",
        description="最大火焰保护",
        color=(30, 144, 255),
        value=65,
        rarity="rare",
        effect="免疫火焰30分钟",
        required_heat=90,
        required_stirs=4,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 魔法能量
    "mana_potion": Potion(
        id="mana_potion",
        name="魔力药水",
        description="恢复魔法能量",
        color=BLUE,
        value=25,
        rarity="uncommon",
        effect="恢复50点魔力",
        required_heat=50,
        required_stirs=5,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    "greater_mana_potion": Potion(
        id="greater_mana_potion",
        name="强效魔力药水",
        description="恢复大量魔法能量",
        color=(65, 105, 225),
        value=55,
        rarity="rare",
        effect="恢复100点魔力",
        required_heat=55,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "super_mana_potion": Potion(
        id="super_mana_potion",
        name="超级魔力药水",
        description="完全恢复魔法能量",
        color=(100, 149, 237),
        value=120,
        rarity="epic",
        effect="恢复全部魔力",
        required_heat=60,
        required_stirs=7,
        heat_tolerance=8,
        stir_tolerance=1
    ),
    
    # 水下呼吸
    "water_breathing_potion": Potion(
        id="water_breathing_potion",
        name="水下呼吸药水",
        description="在水中呼吸",
        color=TEAL,
        value=28,
        rarity="uncommon",
        effect="水下呼吸5分钟",
        required_heat=35,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_water_breathing": Potion(
        id="greater_water_breathing",
        name="强效水下呼吸",
        description="延长水下呼吸时间",
        color=(0, 128, 128),
        value=70,
        rarity="rare",
        effect="水下呼吸30分钟",
        required_heat=30,
        required_stirs=5,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    
    # 夜视药水
    "night_vision_potion": Potion(
        id="night_vision_potion",
        name="夜视药水",
        description="在黑暗中视物",
        color=GREEN,
        value=20,
        rarity="uncommon",
        effect="黑暗中视物10分钟",
        required_heat=45,
        required_stirs=3,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "greater_night_vision": Potion(
        id="greater_night_vision",
        name="强效夜视",
        description="增强黑暗视觉",
        color=(34, 139, 34),
        value=50,
        rarity="rare",
        effect="黑暗中完美视物1小时",
        required_heat=50,
        required_stirs=4,
        heat_tolerance=12,
        stir_tolerance=1
    ),
    
    # 幸运药水
    "luck_potion": Potion(
        id="luck_potion",
        name="幸运药水",
        description="提升运气",
        color=GOLD,
        value=35,
        rarity="rare",
        effect="+15%运气，持续1小时",
        required_heat=65,
        required_stirs=7,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "minor_luck_potion": Potion(
        id="minor_luck_potion",
        name="小型幸运药水",
        description="略微提升运气",
        color=(255, 223, 0),
        value=15,
        rarity="common",
        effect="+5%运气，持续30分钟",
        required_heat=70,
        required_stirs=4,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    
    # 特殊药水
    "confusion_potion": Potion(
        id="confusion_potion",
        name="混乱药水",
        description="造成迷惑",
        color=PINK,
        value=18,
        rarity="uncommon",
        effect="使目标混乱10秒",
        required_heat=55,
        required_stirs=5,
        heat_tolerance=15,
        stir_tolerance=1
    ),
    "venom_potion": Potion(
        id="venom_potion",
        name="毒液药水",
        description="致命毒药",
        color=BROWN,
        value=40,
        rarity="rare",
        effect="每秒10点伤害，持续5秒",
        required_heat=85,
        required_stirs=6,
        heat_tolerance=10,
        stir_tolerance=1
    ),
    "fire_bottle": Potion(
        id="fire_bottle",
        name="火焰瓶",
        description="撞击时爆炸",
        color=YELLOW,
        value=30,
        rarity="uncommon",
        effect="造成小型火焰爆炸",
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
        return "完美"
    elif quality >= 0.7:
        return "优秀"
    elif quality >= 0.5:
        return "良好"
    elif quality >= 0.3:
        return "一般"
    else:
        return "低劣"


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
