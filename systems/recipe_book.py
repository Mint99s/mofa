# 配方图鉴系统

from typing import Dict, List, Set, Optional
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from potions.potion import Potion, get_potion, get_all_potions
from materials.material import Material, get_material, get_all_materials, POTION_RECIPES


class RecipeBook:
    """配方图鉴"""
    
    def __init__(self):
        # 已发现的配方
        self.discovered_potions: Set[str] = set()
        
        # 配方提示（部分发现）
        self.partial_discoveries: Dict[str, Set[str]] = {}
        
        # 尝试过的配方组合
        self.attempted_combinations: Set[frozenset] = set()
    
    def discover_potion(self, potion_id: str) -> bool:
        """
        发现新药水配方
        返回是否是新发现
        """
        if potion_id in self.discovered_potions:
            return False
        
        self.discovered_potions.add(potion_id)
        return True
    
    def is_discovered(self, potion_id: str) -> bool:
        """检查配方是否已发现"""
        return potion_id in self.discovered_potions
    
    def add_partial_discovery(self, potion_id: str, ingredient: str) -> None:
        """添加部分发现（只知道某种材料是配方的一部分）"""
        if potion_id not in self.partial_discoveries:
            self.partial_discoveries[potion_id] = set()
        self.partial_discoveries[potion_id].add(ingredient)
    
    def get_partial_discovery(self, potion_id: str) -> Set[str]:
        """获取部分发现的材料"""
        return self.partial_discoveries.get(potion_id, set())
    
    def record_attempt(self, ingredients: List[str]) -> None:
        """记录尝试过的组合"""
        ingredient_set = frozenset(ingredients)
        self.attempted_combinations.add(ingredient_set)
    
    def has_attempted(self, ingredients: List[str]) -> bool:
        """检查是否尝试过这个组合"""
        ingredient_set = frozenset(ingredients)
        return ingredient_set in self.attempted_combinations
    
    def get_all_recipes(self) -> Dict[str, dict]:
        """
        获取所有配方信息
        返回格式: {potion_id: {
            "potion": Potion对象,
            "ingredients": 材料列表,
            "is_discovered": 是否已发现,
            "partial_info": 部分发现的信息
        }}
        """
        recipes = {}
        
        # 构建反向查找表：药水ID -> 材料组合
        potion_to_ingredients: Dict[str, List[List[str]]] = {}
        for ingredient_set, potion_id in POTION_RECIPES.items():
            if potion_id not in potion_to_ingredients:
                potion_to_ingredients[potion_id] = []
            potion_to_ingredients[potion_id].append(list(ingredient_set))
        
        for potion in get_all_potions():
            potion_id = potion.id
            ingredients_list = potion_to_ingredients.get(potion_id, [])
            
            # 选择第一个配方作为显示配方
            display_ingredients = ingredients_list[0] if ingredients_list else []
            
            # 获取材料对象
            ingredient_objects = []
            for ing_id in display_ingredients:
                mat = get_material(ing_id)
                if mat:
                    ingredient_objects.append(mat)
            
            # 部分发现信息
            partial_info = self.get_partial_discovery(potion_id)
            partial_ingredients = []
            for ing_id in partial_info:
                mat = get_material(ing_id)
                if mat:
                    partial_ingredients.append(mat)
            
            recipes[potion_id] = {
                "potion": potion,
                "ingredients": ingredient_objects,
                "is_discovered": self.is_discovered(potion_id),
                "partial_ingredients": partial_ingredients,
                "total_ingredient_count": len(display_ingredients)
            }
        
        return recipes
    
    def get_discovered_recipes(self) -> Dict[str, dict]:
        """获取已发现的配方"""
        all_recipes = self.get_all_recipes()
        return {
            pid: info for pid, info in all_recipes.items() 
            if info["is_discovered"]
        }
    
    def get_undiscovered_recipes(self) -> Dict[str, dict]:
        """获取未发现的配方"""
        all_recipes = self.get_all_recipes()
        return {
            pid: info for pid, info in all_recipes.items() 
            if not info["is_discovered"]
        }
    
    def get_discovery_stats(self) -> Dict:
        """获取发现统计"""
        total = len(get_all_potions())
        discovered = len(self.discovered_potions)
        
        return {
            "total_recipes": total,
            "discovered_recipes": discovered,
            "undiscovered_recipes": total - discovered,
            "discovery_percentage": (discovered / total * 100) if total > 0 else 0.0,
            "attempted_combinations": len(self.attempted_combinations)
        }
    
    def get_recipes_by_rarity(self) -> Dict[str, List[dict]]:
        """按稀有度分类获取配方"""
        all_recipes = self.get_all_recipes()
        by_rarity = {
            "common": [],
            "uncommon": [],
            "rare": [],
            "epic": [],
            "legendary": []
        }
        
        for pid, info in all_recipes.items():
            potion = info["potion"]
            if potion.rarity in by_rarity:
                by_rarity[potion.rarity].append(info)
        
        return by_rarity
    
    def get_recipes_by_element(self) -> Dict[str, List[dict]]:
        """按元素分类获取配方（根据主要材料）"""
        all_recipes = self.get_all_recipes()
        by_element = {
            "fire": [],
            "water": [],
            "earth": [],
            "air": [],
            "light": [],
            "dark": []
        }
        
        for pid, info in all_recipes.items():
            ingredients = info["ingredients"]
            if ingredients:
                # 使用第一种材料的元素
                main_element = ingredients[0].element
                if main_element in by_element:
                    by_element[main_element].append(info)
        
        return by_element
    
    def suggest_next_recipe(self, available_materials: List[str]) -> Optional[dict]:
        """
        根据可用材料推荐下一个可能的配方
        优先推荐只差一种材料就能发现的配方
        """
        undiscovered = self.get_undiscovered_recipes()
        
        best_suggestion = None
        best_match_count = -1
        
        for pid, info in undiscovered.items():
            # 计算匹配的材料数量
            match_count = 0
            for ing in info["ingredients"]:
                if ing.id in available_materials:
                    match_count += 1
            
            # 优先选择只差1种材料的
            total_needed = info["total_ingredient_count"]
            if match_count >= best_match_count:
                if match_count == total_needed - 1:
                    # 完美候选
                    return info
                best_match_count = match_count
                best_suggestion = info
        
        return best_suggestion
    
    def reset(self) -> None:
        """重置配方图鉴"""
        self.discovered_potions = set()
        self.partial_discoveries = {}
        self.attempted_combinations = set()
