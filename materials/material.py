# 材料系统定义

from dataclasses import dataclass
from typing import Tuple, List
import sys
import os

# 添加父目录到路径，以便导入config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    RED, BLUE, PURPLE, GREEN, ORANGE, PINK, BROWN, WHITE, GOLD, CYAN,
    YELLOW
)


@dataclass
class Material:
    """材料类"""
    id: str
    name: str
    description: str
    color: Tuple[int, int, int]
    rarity: str  # "common", "uncommon", "rare", "epic"
    element: str  # "fire", "water", "earth", "air", "light", "dark"
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if isinstance(other, Material):
            return self.id == other.id
        return False


# 定义所有材料
MATERIALS = {
    "red_herb": Material(
        id="red_herb",
        name="红药草",
        description="带有火焰属性的常见药草",
        color=RED,
        rarity="common",
        element="fire"
    ),
    "blue_mushroom": Material(
        id="blue_mushroom",
        name="蓝蘑菇",
        description="在水源附近生长的蘑菇",
        color=BLUE,
        rarity="common",
        element="water"
    ),
    "crystal": Material(
        id="crystal",
        name="水晶",
        description="纯净的结晶体",
        color=WHITE,
        rarity="common",
        element="earth"
    ),
    "moonflower": Material(
        id="moonflower",
        name="月光花",
        description="只在夜晚绽放的花朵",
        color=PURPLE,
        rarity="uncommon",
        element="light"
    ),
    "dragon_scale": Material(
        id="dragon_scale",
        name="龙鳞",
        description="远古巨龙的鳞片",
        color=ORANGE,
        rarity="epic",
        element="fire"
    ),
    "fairy_dust": Material(
        id="fairy_dust",
        name="精灵尘",
        description="来自精灵翅膀的魔法粉尘",
        color=PINK,
        rarity="rare",
        element="air"
    ),
    "goblin_ear": Material(
        id="goblin_ear",
        name="哥布林耳朵",
        description="晒干的哥布林耳朵",
        color=GREEN,
        rarity="uncommon",
        element="earth"
    ),
    "unicorn_hair": Material(
        id="unicorn_hair",
        name="独角兽鬃毛",
        description="独角兽鬃毛上的一缕",
        color=WHITE,
        rarity="epic",
        element="light"
    ),
    "black_pearl": Material(
        id="black_pearl",
        name="黑珍珠",
        description="来自深海的黑暗珍珠",
        color=BROWN,
        rarity="rare",
        element="dark"
    ),
    "fire_essence": Material(
        id="fire_essence",
        name="火焰精华",
        description="浓缩的火焰能量",
        color=YELLOW,
        rarity="uncommon",
        element="fire"
    )
}

# 材料组合配方（键是材料ID的frozenset，值是药水ID）
# 配方逻辑：2-3种材料组合
POTION_RECIPES = {
    # 治疗药水 - 基础
    frozenset(["red_herb", "blue_mushroom"]): "healing_potion",
    frozenset(["red_herb", "crystal"]): "healing_potion",
    frozenset(["red_herb", "moonflower"]): "greater_healing_potion",
    frozenset(["red_herb", "unicorn_hair"]): "super_healing_potion",
    
    # 力量药水
    frozenset(["red_herb", "dragon_scale"]): "strength_potion",
    frozenset(["fire_essence", "dragon_scale"]): "greater_strength_potion",
    frozenset(["goblin_ear", "dragon_scale"]): "strength_potion",
    
    # 速度药水
    frozenset(["fairy_dust", "blue_mushroom"]): "speed_potion",
    frozenset(["fairy_dust", "moonflower"]): "greater_speed_potion",
    frozenset(["fairy_dust", "unicorn_hair"]): "haste_potion",
    
    # 隐身药水
    frozenset(["moonflower", "fairy_dust"]): "invisibility_potion",
    frozenset(["moonflower", "crystal"]): "invisibility_potion",
    frozenset(["unicorn_hair", "fairy_dust"]): "greater_invisibility_potion",
    
    # 火焰抗性
    frozenset(["crystal", "blue_mushroom"]): "fire_resistance_potion",
    frozenset(["black_pearl", "blue_mushroom"]): "greater_fire_resistance",
    
    # 魔法能量
    frozenset(["moonflower", "crystal", "fairy_dust"]): "mana_potion",
    frozenset(["unicorn_hair", "moonflower"]): "greater_mana_potion",
    frozenset(["fire_essence", "crystal", "moonflower"]): "super_mana_potion",
    
    # 水下呼吸
    frozenset(["blue_mushroom", "fairy_dust"]): "water_breathing_potion",
    frozenset(["black_pearl", "blue_mushroom", "fairy_dust"]): "greater_water_breathing",
    
    # 夜视药水
    frozenset(["moonflower", "goblin_ear"]): "night_vision_potion",
    frozenset(["moonflower", "black_pearl"]): "greater_night_vision",
    
    # 幸运药水
    frozenset(["unicorn_hair", "fairy_dust", "moonflower"]): "luck_potion",
    frozenset(["crystal", "fairy_dust"]): "minor_luck_potion",
    
    # 其他组合
    frozenset(["goblin_ear", "fairy_dust"]): "confusion_potion",
    frozenset(["black_pearl", "dragon_scale"]): "venom_potion",
    frozenset(["fire_essence", "red_herb"]): "fire_bottle",
}


def get_material(material_id: str) -> Material:
    """根据ID获取材料"""
    return MATERIALS.get(material_id)


def get_all_materials() -> List[Material]:
    """获取所有材料"""
    return list(MATERIALS.values())


def get_potion_from_ingredients(ingredients: List[str]) -> str:
    """
    根据材料列表判断制作的药水
    返回药水ID，如果没有匹配的配方返回None
    """
    if len(ingredients) < 2 or len(ingredients) > 3:
        return None
    
    ingredient_set = frozenset(ingredients)
    
    # 精确匹配
    if ingredient_set in POTION_RECIPES:
        return POTION_RECIPES[ingredient_set]
    
    # 检查是否有子集匹配（允许额外材料，但会降低品质）
    # 这里我们简化处理：只有精确匹配才成功
    return None


def is_valid_recipe(ingredients: List[str]) -> bool:
    """检查是否是有效的配方"""
    return get_potion_from_ingredients(ingredients) is not None
