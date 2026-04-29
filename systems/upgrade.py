# 升级系统

from typing import Dict, List, Tuple
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    CRUCIBLE_UPGRADE_COST, HEAT_UPGRADE_COST, STIR_UPGRADE_COST,
    MAX_CRUCIBLE_LEVEL, MAX_HEAT_LEVEL, MAX_STIR_LEVEL,
    INITIAL_MATERIAL_SLOTS, UPGRADED_MATERIAL_SLOTS
)


class UpgradeSystem:
    """升级系统"""
    
    def __init__(self):
        # 各设备等级（从0开始）
        self.crucible_level: int = 0
        self.heat_level: int = 0
        self.stir_level: int = 0
        
        # 升级成本
        self.crucible_costs: List[int] = CRUCIBLE_UPGRADE_COST
        self.heat_costs: List[int] = HEAT_UPGRADE_COST
        self.stir_costs: List[int] = STIR_UPGRADE_COST
        
    def get_crucible_level(self) -> int:
        """获取坩埚等级"""
        return self.crucible_level
    
    def get_heat_level(self) -> int:
        """获取火候等级"""
        return self.heat_level
    
    def get_stir_level(self) -> int:
        """获取搅拌等级"""
        return self.stir_level
    
    def can_upgrade_crucible(self, gold: int) -> Tuple[bool, int, str]:
        """
        检查是否可以升级坩埚
        返回 (是否可以, 花费, 原因)
        """
        if self.crucible_level >= MAX_CRUCIBLE_LEVEL - 1:
            return (False, 0, "Already at max level")
        
        cost = self.crucible_costs[self.crucible_level]
        if gold < cost:
            return (False, cost, "Not enough gold")
        
        return (True, cost, "Can upgrade")
    
    def upgrade_crucible(self, gold: int) -> Tuple[bool, int, int, str]:
        """
        升级坩埚
        返回 (是否成功, 花费, 剩余金币, 消息)
        """
        can_upgrade, cost, reason = self.can_upgrade_crucible(gold)
        
        if not can_upgrade:
            return (False, 0, gold, reason)
        
        self.crucible_level += 1
        return (True, cost, gold - cost, f"Crucible upgraded to level {self.crucible_level + 1}")
    
    def can_upgrade_heat(self, gold: int) -> Tuple[bool, int, str]:
        """检查是否可以升级火候控制"""
        if self.heat_level >= MAX_HEAT_LEVEL - 1:
            return (False, 0, "Already at max level")
        
        cost = self.heat_costs[self.heat_level]
        if gold < cost:
            return (False, cost, "Not enough gold")
        
        return (True, cost, "Can upgrade")
    
    def upgrade_heat(self, gold: int) -> Tuple[bool, int, int, str]:
        """升级火候控制"""
        can_upgrade, cost, reason = self.can_upgrade_heat(gold)
        
        if not can_upgrade:
            return (False, 0, gold, reason)
        
        self.heat_level += 1
        return (True, cost, gold - cost, f"Heat control upgraded to level {self.heat_level + 1}")
    
    def can_upgrade_stir(self, gold: int) -> Tuple[bool, int, str]:
        """检查是否可以升级搅拌"""
        if self.stir_level >= MAX_STIR_LEVEL - 1:
            return (False, 0, "Already at max level")
        
        cost = self.stir_costs[self.stir_level]
        if gold < cost:
            return (False, cost, "Not enough gold")
        
        return (True, cost, "Can upgrade")
    
    def upgrade_stir(self, gold: int) -> Tuple[bool, int, int, str]:
        """升级搅拌"""
        can_upgrade, cost, reason = self.can_upgrade_stir(gold)
        
        if not can_upgrade:
            return (False, 0, gold, reason)
        
        self.stir_level += 1
        return (True, cost, gold - cost, f"Stirring upgraded to level {self.stir_level + 1}")
    
    def get_crucible_effect(self) -> Dict:
        """获取坩埚升级效果"""
        effects = {
            0: {"capacity": 2, "speed_multiplier": 1.0},
            1: {"capacity": 2, "speed_multiplier": 1.15},
            2: {"capacity": 3, "speed_multiplier": 1.3},
            3: {"capacity": 3, "speed_multiplier": 1.5},
            4: {"capacity": 5, "speed_multiplier": 2.0}
        }
        return effects.get(self.crucible_level, effects[0])
    
    def get_heat_effect(self) -> Dict:
        """获取火候升级效果"""
        effects = {
            0: {"precision": 5.0, "recovery_rate": 1.0},
            1: {"precision": 4.0, "recovery_rate": 1.1},
            2: {"precision": 3.0, "recovery_rate": 1.25},
            3: {"precision": 2.0, "recovery_rate": 1.5},
            4: {"precision": 1.0, "recovery_rate": 2.0}
        }
        return effects.get(self.heat_level, effects[0])
    
    def get_stir_effect(self) -> Dict:
        """获取搅拌升级效果"""
        effects = {
            0: {"efficiency": 1.0, "accuracy": 1.0},
            1: {"efficiency": 1.1, "accuracy": 1.05},
            2: {"efficiency": 1.25, "accuracy": 1.1},
            3: {"efficiency": 1.5, "accuracy": 1.15},
            4: {"efficiency": 2.0, "accuracy": 1.25}
        }
        return effects.get(self.stir_level, effects[0])
    
    def get_material_slots(self) -> int:
        """根据坩埚等级获取材料槽位"""
        if self.crucible_level >= 2:
            return UPGRADED_MATERIAL_SLOTS
        return INITIAL_MATERIAL_SLOTS
    
    def get_upgrade_info(self) -> Dict:
        """获取所有升级信息"""
        crucible_cost = self.crucible_costs[self.crucible_level] if self.crucible_level < len(self.crucible_costs) else None
        heat_cost = self.heat_costs[self.heat_level] if self.heat_level < len(self.heat_costs) else None
        stir_cost = self.stir_costs[self.stir_level] if self.stir_level < len(self.stir_costs) else None
        
        return {
            "crucible": {
                "level": self.crucible_level,
                "max_level": MAX_CRUCIBLE_LEVEL,
                "cost": crucible_cost,
                "effect": self.get_crucible_effect()
            },
            "heat": {
                "level": self.heat_level,
                "max_level": MAX_HEAT_LEVEL,
                "cost": heat_cost,
                "effect": self.get_heat_effect()
            },
            "stir": {
                "level": self.stir_level,
                "max_level": MAX_STIR_LEVEL,
                "cost": stir_cost,
                "effect": self.get_stir_effect()
            },
            "material_slots": self.get_material_slots()
        }
    
    def get_total_upgrade_cost(self) -> int:
        """计算所有升级的总成本"""
        total = 0
        for i in range(self.crucible_level):
            if i < len(self.crucible_costs):
                total += self.crucible_costs[i]
        for i in range(self.heat_level):
            if i < len(self.heat_costs):
                total += self.heat_costs[i]
        for i in range(self.stir_level):
            if i < len(self.stir_costs):
                total += self.stir_costs[i]
        return total
    
    def reset(self) -> None:
        """重置升级"""
        self.crucible_level = 0
        self.heat_level = 0
        self.stir_level = 0
