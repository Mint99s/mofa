# 订单系统

from typing import List, Optional, Tuple
import random
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from potions.potion import (
    Potion, get_all_potions, get_potion,
    calculate_potion_quality, get_quality_level, calculate_final_value
)
from config import ORDER_TIME_LIMIT


class Order:
    """订单类"""
    
    def __init__(self, customer_name: str, potion_id: str, urgency: str = "normal"):
        self.customer_name = customer_name
        self.potion_id = potion_id
        self.urgency = urgency  # "low", "normal", "high", "critical"
        self.time_remaining = self._get_time_by_urgency()
        self.is_active = True
        self.is_completed = False
        self.quality_received: float = 0.0
        self.payment_received: int = 0
        self.satisfaction_change: int = 0
        
        # 获取药水信息
        potion = get_potion(potion_id)
        self.potion_name = potion.name if potion else "Unknown"
        self.potion_value = potion.value if potion else 10
        self.required_heat = potion.required_heat if potion else 50
        self.required_stirs = potion.required_stirs if potion else 3
        
    def _get_time_by_urgency(self) -> int:
        """根据紧急程度获取时间限制"""
        times = {
            "low": ORDER_TIME_LIMIT * 1.5,
            "normal": ORDER_TIME_LIMIT,
            "high": ORDER_TIME_LIMIT * 0.75,
            "critical": ORDER_TIME_LIMIT * 0.5
        }
        return int(times.get(self.urgency, ORDER_TIME_LIMIT))
    
    def get_urgency_color(self) -> Tuple[int, int, int]:
        """获取紧急程度的颜色"""
        colors = {
            "low": (0, 255, 0),      # Green
            "normal": (255, 255, 0),  # Yellow
            "high": (255, 165, 0),    # Orange
            "critical": (255, 0, 0)   # Red
        }
        return colors.get(self.urgency, (255, 255, 255))
    
    def tick_timer(self, delta_time: float) -> bool:
        """
        更新计时器
        返回是否超时
        """
        if not self.is_active:
            return False
        
        self.time_remaining -= delta_time
        if self.time_remaining <= 0:
            self.time_remaining = 0
            self.is_active = False
            return True
        return False
    
    def get_time_percentage(self) -> float:
        """获取时间剩余百分比"""
        max_time = self._get_time_by_urgency()
        if max_time <= 0:
            return 0.0
        return self.time_remaining / max_time
    
    def complete_order(self, quality: float, satisfaction_change: int) -> int:
        """
        完成订单
        返回获得的金币
        """
        self.is_completed = True
        self.is_active = False
        self.quality_received = quality
        self.satisfaction_change = satisfaction_change
        
        # 计算最终付款
        potion = get_potion(self.potion_id)
        if potion:
            self.payment_received = calculate_final_value(potion, quality)
        else:
            self.payment_received = self.potion_value
        
        # 紧急程度加成
        if self.urgency == "high":
            self.payment_received = int(self.payment_received * 1.2)
        elif self.urgency == "critical":
            self.payment_received = int(self.payment_received * 1.5)
        
        return self.payment_received
    
    def fail_order(self, satisfaction_change: int) -> None:
        """订单失败"""
        self.is_active = False
        self.satisfaction_change = satisfaction_change
        self.payment_received = 0


class OrderManager:
    """订单管理器"""
    
    def __init__(self):
        self.active_orders: List[Order] = []
        self.completed_orders: List[Order] = []
        self.max_active_orders = 3
        
        # 顾客名字库
        self.customer_names = [
            "Alaric the Wizard", "Bran the Brave", "Celia the Seeker",
            "Darius the Hunter", "Elara the Healer", "Finn the Rogue",
            "Gareth the Knight", "Hilda the Alchemist", "Ian the Scholar",
            "Jasmine the Enchantress", "Kael the Barbarian", "Luna the Mage",
            "Marcus the Merchant", "Nora the Bard", "Owen the Paladin",
            "Pyra the Pyromancer", "Quinn the Scout", "Raven the Assassin",
            "Sage the Sage", "Tara the Templar", "Uriel the Cleric",
            "Vex the Necromancer", "Willow the Druid", "Xander the Warrior",
            "Yara the Ranger", "Zara the Sorceress"
        ]
    
    def generate_order(self) -> Optional[Order]:
        """生成随机订单"""
        if len(self.active_orders) >= self.max_active_orders:
            return None
        
        # 获取所有药水
        all_potions = get_all_potions()
        
        # 根据稀有度权重选择
        weights = {
            "common": 40,
            "uncommon": 30,
            "rare": 20,
            "epic": 8,
            "legendary": 2
        }
        
        weighted_potions = []
        for potion in all_potions:
            weight = weights.get(potion.rarity, 10)
            weighted_potions.extend([potion.id] * weight)
        
        if not weighted_potions:
            return None
        
        potion_id = random.choice(weighted_potions)
        customer_name = random.choice(self.customer_names)
        
        # 随机紧急程度
        urgencies = ["low", "normal", "normal", "normal", "high", "critical"]
        urgency = random.choice(urgencies)
        
        order = Order(customer_name, potion_id, urgency)
        self.active_orders.append(order)
        
        return order
    
    def get_order(self, index: int) -> Optional[Order]:
        """获取指定索引的订单"""
        if 0 <= index < len(self.active_orders):
            return self.active_orders[index]
        return None
    
    def get_all_active_orders(self) -> List[Order]:
        """获取所有活跃订单"""
        return self.active_orders.copy()
    
    def remove_order(self, order: Order) -> bool:
        """移除订单"""
        if order in self.active_orders:
            self.active_orders.remove(order)
            return True
        return False
    
    def complete_order(self, order: Order, quality: float, satisfaction_change: int) -> int:
        """完成订单"""
        if order not in self.active_orders:
            return 0
        
        payment = order.complete_order(quality, satisfaction_change)
        self.completed_orders.append(order)
        self.active_orders.remove(order)
        
        return payment
    
    def fail_order(self, order: Order, satisfaction_change: int) -> None:
        """订单失败"""
        if order in self.active_orders:
            order.fail_order(satisfaction_change)
            self.completed_orders.append(order)
            self.active_orders.remove(order)
    
    def update_orders(self, delta_time: float) -> List[Order]:
        """
        更新所有订单计时器
        返回超时的订单列表
        """
        timed_out = []
        for order in self.active_orders[:]:  # 使用切片副本进行迭代
            if order.tick_timer(delta_time):
                timed_out.append(order)
        return timed_out
    
    def get_order_count(self) -> int:
        """获取活跃订单数量"""
        return len(self.active_orders)
    
    def get_completed_count(self) -> int:
        """获取已完成订单数量"""
        return len([o for o in self.completed_orders if o.is_completed])
    
    def get_failed_count(self) -> int:
        """获取失败订单数量"""
        return len([o for o in self.completed_orders if not o.is_completed])
    
    def clear_all(self) -> None:
        """清空所有订单"""
        self.active_orders = []
        self.completed_orders = []
    
    def get_daily_summary(self) -> dict:
        """获取每日摘要"""
        completed = self.get_completed_count()
        failed = self.get_failed_count()
        total_gold = sum(o.payment_received for o in self.completed_orders)
        
        return {
            "completed": completed,
            "failed": failed,
            "total_gold": total_gold,
            "total_orders": completed + failed
        }
