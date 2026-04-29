# 游戏状态管理

from typing import Optional, Dict
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    INITIAL_GOLD, INITIAL_SATISFACTION, MIN_SATISFACTION, MAX_SATISFACTION,
    DAY_DURATION, CUSTOMERS_PER_DAY
)
from systems.inventory import Inventory
from systems.order import OrderManager
from systems.upgrade import UpgradeSystem
from systems.customer import CustomerManager


class GameState:
    """游戏状态管理"""
    
    def __init__(self):
        # 核心资源
        self.gold: int = INITIAL_GOLD
        self.satisfaction: float = INITIAL_SATISFACTION
        
        # 游戏状态
        self.day: int = 1
        self.is_game_over: bool = False
        self.game_over_reason: str = ""
        self.is_day_complete: bool = False
        self.is_paused: bool = False
        
        # 每日计时器
        self.day_timer: float = DAY_DURATION
        self.customers_served_today: int = 0
        self.orders_completed_today: int = 0
        self.orders_failed_today: int = 0
        self.gold_earned_today: int = 0
        
        # 子系统
        self.inventory: Inventory = Inventory()
        self.order_manager: OrderManager = OrderManager()
        self.upgrade_system: UpgradeSystem = UpgradeSystem()
        self.customer_manager: CustomerManager = CustomerManager()
        
        # 坩埚状态
        self.cauldron_heat: float = 0.0
        self.cauldron_stirs: int = 0
        self.cauldron_ingredients: list = []
        self.is_brewing: bool = False
        self.brewing_time: float = 0.0
        
        # 记录统计
        self.total_orders_completed: int = 0
        self.total_orders_failed: int = 0
        self.total_gold_earned: int = 0
        self.highest_day_gold: int = 0
        
    def add_gold(self, amount: int) -> int:
        """添加金币"""
        if amount > 0:
            self.gold += amount
            self.gold_earned_today += amount
            self.total_gold_earned += amount
        return self.gold
    
    def spend_gold(self, amount: int) -> bool:
        """花费金币"""
        if self.gold >= amount:
            self.gold -= amount
            return True
        return False
    
    def get_gold(self) -> int:
        """获取当前金币"""
        return self.gold
    
    def add_satisfaction(self, amount: float) -> float:
        """添加满意度"""
        self.satisfaction = max(MIN_SATISFACTION, min(MAX_SATISFACTION, self.satisfaction + amount))
        
        # 检查游戏结束条件
        if self.satisfaction <= MIN_SATISFACTION:
            self.game_over("Customer satisfaction dropped too low!")
        
        return self.satisfaction
    
    def get_satisfaction(self) -> float:
        """获取当前满意度"""
        return self.satisfaction
    
    def game_over(self, reason: str) -> None:
        """游戏结束"""
        self.is_game_over = True
        self.game_over_reason = reason
    
    def check_game_over(self) -> tuple:
        """
        检查游戏结束条件
        返回 (是否结束, 结束原因)
        """
        if self.is_game_over:
            return (True, self.game_over_reason)
        
        # 满意度过低
        if self.satisfaction <= MIN_SATISFACTION:
            return (True, "Customer satisfaction dropped to 0!")
        
        # 连续多天失败（可选）
        if self.day >= 3 and self.total_orders_failed >= 5 and self.total_orders_completed == 0:
            return (True, "Too many failed orders - shop closed!")
        
        return (False, "")
    
    def update_day_timer(self, delta_time: float) -> bool:
        """
        更新每日计时器
        返回是否一天结束
        """
        if self.is_paused or self.is_day_complete:
            return False
        
        self.day_timer -= delta_time
        
        if self.day_timer <= 0:
            self.day_timer = 0
            self.end_day()
            return True
        
        return False
    
    def get_day_time_percentage(self) -> float:
        """获取一天剩余时间百分比"""
        return self.day_timer / DAY_DURATION
    
    def end_day(self) -> Dict:
        """
        结束一天
        返回每日摘要
        """
        self.is_day_complete = True
        
        # 更新每日最高收入
        if self.gold_earned_today > self.highest_day_gold:
            self.highest_day_gold = self.gold_earned_today
        
        # 获取各系统的每日摘要
        order_summary = self.order_manager.get_daily_summary()
        customer_summary = self.customer_manager.get_daily_summary()
        
        self.total_orders_completed += order_summary["completed"]
        self.total_orders_failed += order_summary["failed"]
        self.orders_completed_today = order_summary["completed"]
        self.orders_failed_today = order_summary["failed"]
        
        # 计算满意度变化（一天结束时的额外调整）
        # 如果完成了所有订单，获得小奖励
        if order_summary["completed"] >= 3 and order_summary["failed"] == 0:
            self.add_satisfaction(5.0)
        
        daily_summary = {
            "day": self.day,
            "gold_earned": self.gold_earned_today,
            "orders_completed": order_summary["completed"],
            "orders_failed": order_summary["failed"],
            "customers_happy": customer_summary["happy_customers"],
            "customers_angry": customer_summary["angry_customers"],
            "current_gold": self.gold,
            "current_satisfaction": self.satisfaction
        }
        
        return daily_summary
    
    def start_new_day(self) -> None:
        """开始新的一天"""
        self.day += 1
        self.day_timer = DAY_DURATION
        self.is_day_complete = False
        self.gold_earned_today = 0
        self.orders_completed_today = 0
        self.orders_failed_today = 0
        self.customers_served_today = 0
        
        # 重置订单和顾客
        self.order_manager.clear_all()
        self.customer_manager.clear_all()
        
        # 重置坩埚
        self.reset_cauldron()
        
        # 生成初始订单
        for _ in range(2):
            self.order_manager.generate_order()
    
    def reset_cauldron(self) -> None:
        """重置坩埚状态"""
        self.cauldron_heat = 0.0
        self.cauldron_stirs = 0
        self.cauldron_ingredients = []
        self.is_brewing = False
        self.brewing_time = 0.0
    
    def add_ingredient(self, material_id: str) -> bool:
        """添加材料到坩埚"""
        max_slots = self.upgrade_system.get_material_slots()
        
        if len(self.cauldron_ingredients) >= max_slots:
            return False
        
        if not self.inventory.has_material(material_id):
            return False
        
        # 从库存移除并添加到坩埚
        if self.inventory.remove_material(material_id):
            self.cauldron_ingredients.append(material_id)
            return True
        
        return False
    
    def remove_ingredient(self, index: int) -> bool:
        """从坩埚移除材料"""
        if 0 <= index < len(self.cauldron_ingredients):
            material_id = self.cauldron_ingredients.pop(index)
            self.inventory.add_material(material_id)
            return True
        return False
    
    def adjust_heat(self, delta: float) -> float:
        """调整火候"""
        # 根据升级系统调整精度
        heat_effect = self.upgrade_system.get_heat_effect()
        precision = heat_effect["precision"]
        
        # 实际调整值
        actual_delta = delta * precision
        
        self.cauldron_heat = max(0.0, min(100.0, self.cauldron_heat + actual_delta))
        return self.cauldron_heat
    
    def stir(self) -> int:
        """搅拌"""
        # 根据升级系统调整效率
        stir_effect = self.upgrade_system.get_stir_effect()
        efficiency = stir_effect["efficiency"]
        
        # 每次搅拌增加的次数
        stirs_added = int(efficiency) if efficiency >= 1 else 1
        self.cauldron_stirs += stirs_added
        
        return self.cauldron_stirs
    
    def get_status(self) -> Dict:
        """获取完整游戏状态"""
        return {
            "gold": self.gold,
            "satisfaction": self.satisfaction,
            "day": self.day,
            "day_timer": self.day_timer,
            "is_game_over": self.is_game_over,
            "is_day_complete": self.is_day_complete,
            "is_paused": self.is_paused,
            "cauldron_heat": self.cauldron_heat,
            "cauldron_stirs": self.cauldron_stirs,
            "cauldron_ingredients": self.cauldron_ingredients.copy(),
            "is_brewing": self.is_brewing,
            "total_orders_completed": self.total_orders_completed,
            "total_orders_failed": self.total_orders_failed,
            "total_gold_earned": self.total_gold_earned
        }
    
    def get_statistics(self) -> Dict:
        """获取游戏统计"""
        return {
            "total_days": self.day,
            "total_orders_completed": self.total_orders_completed,
            "total_orders_failed": self.total_orders_failed,
            "total_gold_earned": self.total_gold_earned,
            "highest_day_gold": self.highest_day_gold,
            "current_gold": self.gold,
            "current_satisfaction": self.satisfaction
        }
