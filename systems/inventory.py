# 库存系统

from typing import Dict, List, Optional
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from materials.material import Material, get_material, get_all_materials
from potions.potion import Potion, get_potion, get_all_potions
from config import INITIAL_INVENTORY, MATERIAL_PRICES


class Inventory:
    """库存管理类"""
    
    def __init__(self):
        # 材料库存
        self.materials: Dict[str, int] = INITIAL_INVENTORY.copy()
        
        # 已制作的药水库存
        self.potions: Dict[str, int] = {}
        
        # 已发现的配方
        self.discovered_recipes: set = set()
        
        # 材料槽位数量
        self.material_slots: int = 3
        
    def get_material_quantity(self, material_id: str) -> int:
        """获取材料数量"""
        return self.materials.get(material_id, 0)
    
    def has_material(self, material_id: str, quantity: int = 1) -> bool:
        """检查是否有足够的材料"""
        return self.get_material_quantity(material_id) >= quantity
    
    def add_material(self, material_id: str, quantity: int = 1) -> bool:
        """添加材料"""
        if quantity <= 0:
            return False
        self.materials[material_id] = self.get_material_quantity(material_id) + quantity
        return True
    
    def remove_material(self, material_id: str, quantity: int = 1) -> bool:
        """移除材料"""
        if not self.has_material(material_id, quantity):
            return False
        self.materials[material_id] -= quantity
        if self.materials[material_id] <= 0:
            del self.materials[material_id]
        return True
    
    def get_potion_quantity(self, potion_id: str) -> int:
        """获取药水数量"""
        return self.potions.get(potion_id, 0)
    
    def has_potion(self, potion_id: str, quantity: int = 1) -> bool:
        """检查是否有足够的药水"""
        return self.get_potion_quantity(potion_id) >= quantity
    
    def add_potion(self, potion_id: str, quantity: int = 1) -> bool:
        """添加药水到库存"""
        if quantity <= 0:
            return False
        self.potions[potion_id] = self.get_potion_quantity(potion_id) + quantity
        return True
    
    def remove_potion(self, potion_id: str, quantity: int = 1) -> bool:
        """移除药水"""
        if not self.has_potion(potion_id, quantity):
            return False
        self.potions[potion_id] -= quantity
        if self.potions[potion_id] <= 0:
            del self.potions[potion_id]
        return True
    
    def get_available_materials(self) -> List[tuple]:
        """获取所有可用的材料（ID和数量）"""
        return [(mid, qty) for mid, qty in self.materials.items() if qty > 0]
    
    def get_available_potions(self) -> List[tuple]:
        """获取所有可用的药水（ID和数量）"""
        return [(pid, qty) for pid, qty in self.potions.items() if qty > 0]
    
    def discover_recipe(self, potion_id: str) -> bool:
        """发现新配方"""
        if potion_id in self.discovered_recipes:
            return False
        self.discovered_recipes.add(potion_id)
        return True
    
    def is_recipe_discovered(self, potion_id: str) -> bool:
        """检查配方是否已发现"""
        return potion_id in self.discovered_recipes
    
    def get_discovered_recipes(self) -> set:
        """获取所有已发现的配方"""
        return self.discovered_recipes.copy()
    
    def set_material_slots(self, slots: int) -> None:
        """设置材料槽位数量"""
        self.material_slots = max(3, slots)
    
    def get_material_slots(self) -> int:
        """获取材料槽位数量"""
        return self.material_slots
    
    def get_material_price(self, material_id: str) -> int:
        """获取材料价格"""
        return MATERIAL_PRICES.get(material_id, 10)
    
    def can_buy_material(self, material_id: str, gold: int, quantity: int = 1) -> bool:
        """检查是否能购买材料"""
        price = self.get_material_price(material_id) * quantity
        return gold >= price
    
    def buy_material(self, material_id: str, gold: int, quantity: int = 1) -> tuple:
        """
        购买材料
        返回 (是否成功, 花费金币, 剩余金币)
        """
        if not self.can_buy_material(material_id, gold, quantity):
            return (False, 0, gold)
        
        price = self.get_material_price(material_id) * quantity
        if self.add_material(material_id, quantity):
            return (True, price, gold - price)
        return (False, 0, gold)
    
    def get_total_materials_value(self) -> int:
        """计算所有材料的总价值"""
        total = 0
        for mid, qty in self.materials.items():
            total += self.get_material_price(mid) * qty
        return total
    
    def get_total_potions_value(self) -> int:
        """计算所有药水的总价值"""
        total = 0
        for pid, qty in self.potions.items():
            potion = get_potion(pid)
            if potion:
                total += potion.value * qty
        return total
    
    def get_status(self) -> dict:
        """获取库存状态"""
        return {
            "materials_count": len(self.get_available_materials()),
            "potions_count": len(self.get_available_potions()),
            "discovered_recipes": len(self.discovered_recipes),
            "material_slots": self.material_slots
        }
