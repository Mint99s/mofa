# 顾客系统

from typing import List, Dict, Optional
import random
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from potions.potion import get_potion, calculate_potion_quality
from config import (
    SATISFACTION_SUCCESS, SATISFACTION_FAIL, SATISFACTION_WRONG_POTION
)


class Customer:
    """顾客类"""
    
    def __init__(self, name: str, mood: str = "neutral", patience: float = 100.0):
        self.name = name
        self.mood = mood  # "happy", "neutral", "angry", "impatient"
        self.patience = patience
        self.max_patience = 100.0
        self.is_served = False
        self.satisfaction_change = 0
        
        # 视觉属性（用于绘制）
        self.face_type = random.randint(0, 3)
        self.hair_color = self._get_random_hair_color()
        self.skin_color = self._get_random_skin_color()
        self.clothing_color = self._get_random_clothing_color()
        
    def _get_random_hair_color(self) -> tuple:
        """获取随机头发颜色"""
        colors = [
            (50, 30, 10),    # 深棕
            (100, 70, 30),   # 棕色
            (255, 200, 100), # 金色
            (0, 0, 0),       # 黑色
            (180, 50, 50),   # 红色
            (200, 200, 200)  # 白色/灰色
        ]
        return random.choice(colors)
    
    def _get_random_skin_color(self) -> tuple:
        """获取随机肤色"""
        colors = [
            (255, 220, 200), # 浅色
            (240, 200, 170), # 中等
            (200, 160, 130), # 较深
            (170, 120, 90),  # 深色
        ]
        return random.choice(colors)
    
    def _get_random_clothing_color(self) -> tuple:
        """获取随机服装颜色"""
        colors = [
            (100, 100, 200), # 蓝色
            (200, 100, 100), # 红色
            (100, 200, 100), # 绿色
            (150, 100, 200), # 紫色
            (200, 150, 100), # 橙色
            (100, 150, 150), # 青色
        ]
        return random.choice(colors)
    
    def update_patience(self, delta_time: float, multiplier: float = 1.0) -> None:
        """更新耐心值"""
        if self.is_served:
            return
        
        decay_rate = 5.0 * multiplier  # 每秒减少的耐心值
        self.patience -= decay_rate * delta_time
        
        if self.patience <= 0:
            self.patience = 0
            self.mood = "angry"
        elif self.patience < 30:
            self.mood = "impatient"
        elif self.patience < 60:
            self.mood = "neutral"
        else:
            self.mood = "happy"
    
    def get_patience_percentage(self) -> float:
        """获取耐心百分比"""
        return self.patience / self.max_patience
    
    def evaluate_order(self, potion_id: str, actual_heat: int, actual_stirs: int, 
                       order_potion_id: str) -> tuple:
        """
        评估订单完成情况
        返回 (是否成功, 满意度变化, 品质)
        """
        self.is_served = True
        
        # 检查药水是否正确
        if potion_id != order_potion_id:
            # 药水错误
            self.satisfaction_change = SATISFACTION_WRONG_POTION
            self.mood = "angry"
            return (False, self.satisfaction_change, 0.0)
        
        # 计算品质
        potion = get_potion(potion_id)
        if not potion:
            self.satisfaction_change = SATISFACTION_FAIL
            self.mood = "angry"
            return (False, self.satisfaction_change, 0.0)
        
        quality = calculate_potion_quality(potion, actual_heat, actual_stirs)
        
        # 根据品质和心情确定满意度
        if quality >= 0.7:
            # 好品质
            if self.mood == "happy":
                self.satisfaction_change = SATISFACTION_SUCCESS + 5
            elif self.mood == "neutral":
                self.satisfaction_change = SATISFACTION_SUCCESS
            elif self.mood == "impatient":
                self.satisfaction_change = SATISFACTION_SUCCESS - 3
            else:  # angry
                self.satisfaction_change = SATISFACTION_SUCCESS - 5
            self.mood = "happy"
            return (True, self.satisfaction_change, quality)
        
        elif quality >= 0.5:
            # 一般品质
            if self.mood == "happy":
                self.satisfaction_change = 5
            elif self.mood == "neutral":
                self.satisfaction_change = 3
            elif self.mood == "impatient":
                self.satisfaction_change = -2
            else:  # angry
                self.satisfaction_change = -5
            self.mood = "neutral"
            return (True, self.satisfaction_change, quality)
        
        else:
            # 差品质
            if self.mood in ["happy", "neutral"]:
                self.satisfaction_change = SATISFACTION_WRONG_POTION
            else:
                self.satisfaction_change = SATISFACTION_FAIL
            self.mood = "angry"
            return (False, self.satisfaction_change, quality)
    
    def leave_angry(self) -> int:
        """顾客愤怒离开"""
        self.is_served = True
        self.satisfaction_change = SATISFACTION_FAIL
        self.mood = "angry"
        return self.satisfaction_change
    
    def get_mood_color(self) -> tuple:
        """根据心情获取颜色"""
        mood_colors = {
            "happy": (0, 255, 0),
            "neutral": (255, 255, 0),
            "impatient": (255, 165, 0),
            "angry": (255, 0, 0)
        }
        return mood_colors.get(self.mood, (255, 255, 255))


class CustomerManager:
    """顾客管理器"""
    
    def __init__(self):
        self.customers: List[Customer] = []
        self.max_customers = 3
        self.customer_spawn_timer = 0
        self.spawn_interval = 15.0  # 秒
        
        # 顾客名字库
        self.customer_names = [
            "Alaric", "Bran", "Celia", "Darius", "Elara", "Finn",
            "Gareth", "Hilda", "Ian", "Jasmine", "Kael", "Luna",
            "Marcus", "Nora", "Owen", "Pyra", "Quinn", "Raven",
            "Sage", "Tara", "Uriel", "Vex", "Willow", "Xander",
            "Yara", "Zara", "Arthur", "Belladonna", "Cedric",
            "Dahlia", "Erik", "Freya", "Gideon", "Helena", "Isaac",
            "Juniper", "Kai", "Lilith", "Mordred", "Nimue", "Orion",
            "Persephone", "Rhys", "Seraphina", "Tristan", "Ulric",
            "Vivienne", "Walden", "Xenia", "Yvonne", "Zephyr"
        ]
    
    def spawn_customer(self) -> Optional[Customer]:
        """生成新顾客"""
        if len(self.customers) >= self.max_customers:
            return None
        
        name = random.choice(self.customer_names)
        
        # 随机初始心情和耐心
        moods = ["happy", "neutral", "neutral", "impatient"]
        mood = random.choice(moods)
        
        # 根据心情设置初始耐心
        if mood == "happy":
            patience = random.uniform(80, 100)
        elif mood == "neutral":
            patience = random.uniform(50, 80)
        else:  # impatient
            patience = random.uniform(30, 50)
        
        customer = Customer(name, mood, patience)
        self.customers.append(customer)
        
        return customer
    
    def remove_customer(self, customer: Customer) -> bool:
        """移除顾客"""
        if customer in self.customers:
            self.customers.remove(customer)
            return True
        return False
    
    def update_customers(self, delta_time: float) -> List[Customer]:
        """
        更新所有顾客
        返回超时离开的顾客列表
        """
        left_customers = []
        
        for customer in self.customers[:]:
            customer.update_patience(delta_time)
            
            if customer.patience <= 0 and not customer.is_served:
                customer.leave_angry()
                left_customers.append(customer)
                self.customers.remove(customer)
        
        # 更新生成计时器
        self.customer_spawn_timer += delta_time
        if self.customer_spawn_timer >= self.spawn_interval:
            self.customer_spawn_timer = 0
            self.spawn_customer()
        
        return left_customers
    
    def get_customer_by_index(self, index: int) -> Optional[Customer]:
        """通过索引获取顾客"""
        if 0 <= index < len(self.customers):
            return self.customers[index]
        return None
    
    def get_unserved_customers(self) -> List[Customer]:
        """获取未服务的顾客"""
        return [c for c in self.customers if not c.is_served]
    
    def get_customer_count(self) -> int:
        """获取当前顾客数量"""
        return len(self.customers)
    
    def clear_all(self) -> None:
        """清空所有顾客"""
        self.customers = []
        self.customer_spawn_timer = 0
    
    def get_daily_summary(self) -> dict:
        """获取每日摘要"""
        happy_count = sum(1 for c in self.customers if c.mood == "happy" and c.is_served)
        angry_count = sum(1 for c in self.customers if c.mood == "angry")
        
        return {
            "total_served": len([c for c in self.customers if c.is_served]),
            "happy_customers": happy_count,
            "angry_customers": angry_count
        }
