# 魔法药水工坊 - 主游戏文件

import pygame
import sys
import os
from typing import Optional, List, Dict

# 初始化游戏
pygame.init()
pygame.font.init()

# 导入配置
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    WHITE, BLACK, GRAY, DARK_GRAY, GOLD, RED, GREEN, BLUE, YELLOW,
    PURPLE, ORANGE, PINK, BROWN, CYAN,
    WORKSHOP_BG, FLOOR_COLOR,
    INITIAL_HEAT, MAX_HEAT, MIN_HEAT,
    SATISFACTION_SUCCESS, SATISFACTION_FAIL, SATISFACTION_WRONG_POTION
)

# 导入游戏系统
from systems.game_state import GameState
from systems.inventory import Inventory
from systems.order import OrderManager, Order
from systems.upgrade import UpgradeSystem
from systems.customer import CustomerManager, Customer
from systems.recipe_book import RecipeBook

# 导入材料和药水
from materials.material import Material, get_material, get_all_materials, get_potion_from_ingredients
from potions.potion import (
    Potion, get_potion, get_all_potions,
    calculate_potion_quality, get_quality_level, calculate_final_value
)

# 导入UI元素
from interfaces.ui_elements import Button, Label, ProgressBar, InventorySlot, Panel, MessagePopup


class MagicPotionShop:
    """魔法药水工坊主类"""
    
    def __init__(self):
        # 屏幕设置
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("魔法药水工坊")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # 游戏状态
        self.game_state = GameState()
        self.recipe_book = RecipeBook()
        
        # 选中的材料
        self.selected_material: Optional[str] = None
        self.selected_order_index: int = -1
        
        # 游戏阶段
        self.game_phase = "menu"  # menu, playing, day_summary, game_over, recipe_book, shop
        
        # 上次更新时间
        self.last_update_time = pygame.time.get_ticks()
        
        # 创建UI元素
        self._create_ui_elements()
        
        # 消息弹窗
        self.message_popup = MessagePopup(
            SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 - 150,
            400, 300, "", ""
        )
    
    def _create_ui_elements(self):
        """创建所有UI元素"""
        # 主菜单按钮
        self.start_button = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50,
            200, 60, "开始游戏",
            GOLD, YELLOW, BLACK, 32
        )
        self.quit_button = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 30,
            200, 60, "退出游戏",
            GRAY, DARK_GRAY, BLACK, 32
        )
        
        # 游戏中的UI
        # 顶部状态栏
        self.gold_label = Label(20, 10, "金币: 0", 28, GOLD)
        self.satisfaction_label = Label(200, 10, "满意度: 100%", 28, GREEN)
        self.day_label = Label(500, 10, "第 1 天", 28, BLACK)
        self.time_label = Label(700, 10, "时间: 0:00", 28, RED)
        
        # 满意度进度条
        self.satisfaction_bar = ProgressBar(200, 45, 200, 20, 0, 100, 100, GREEN, DARK_GRAY)
        
        # 坩埚区域
        self.cauldron_rect = pygame.Rect(500, 200, 200, 200)
        
        # 火候控制
        self.heat_up_button = Button(720, 300, 60, 40, "加热+", RED, (255, 100, 100), WHITE)
        self.heat_down_button = Button(720, 350, 60, 40, "降温-", BLUE, (100, 100, 255), WHITE)
        self.heat_bar = ProgressBar(500, 420, 200, 25, 0, 100, 0, RED, DARK_GRAY)
        self.heat_label = Label(500, 400, "火候: 0", 20, BLACK)
        
        # 搅拌按钮
        self.stir_button = Button(500, 460, 200, 50, "搅拌!", ORANGE, YELLOW, BLACK, 28)
        self.stir_label = Label(500, 520, "搅拌次数: 0", 20, BLACK)
        
        # 酿造按钮
        self.brew_button = Button(500, 560, 200, 50, "酿造药水", PURPLE, PINK, WHITE, 28)
        self.reset_button = Button(500, 620, 200, 40, "重置坩埚", GRAY, DARK_GRAY, BLACK)
        
        # 坩埚材料槽位
        self.cauldron_slots: List[InventorySlot] = []
        for i in range(5):
            slot = InventorySlot(350 + i * 55, 120, 50)
            self.cauldron_slots.append(slot)
        
        # 材料库存区域
        self.material_slots: List[InventorySlot] = []
        for row in range(4):
            for col in range(3):
                x = 20 + col * 70
                y = 80 + row * 70
                slot = InventorySlot(x, y, 60)
                self.material_slots.append(slot)
        
        # 订单区域
        self.order_panel = Panel(800, 80, 380, 300, "订单")
        
        # 顾客区域
        self.customer_panel = Panel(800, 400, 380, 200, "顾客")
        
        # 右侧按钮
        self.recipe_book_button = Button(800, 620, 120, 40, "配方书", BLUE, CYAN, WHITE)
        self.shop_button = Button(930, 620, 120, 40, "商店", GOLD, YELLOW, BLACK)
        self.pause_button = Button(1060, 620, 120, 40, "暂停", GRAY, DARK_GRAY, BLACK)
        
        # 配方书界面元素
        self.recipe_back_button = Button(50, SCREEN_HEIGHT - 80, 150, 50, "返回", GRAY, DARK_GRAY, BLACK)
        
        # 商店界面元素
        self.shop_back_button = Button(50, SCREEN_HEIGHT - 80, 150, 50, "返回", GRAY, DARK_GRAY, BLACK)
        self.shop_slots: List[InventorySlot] = []
        for row in range(3):
            for col in range(4):
                x = 200 + col * 200
                y = 150 + row * 150
                slot = InventorySlot(x, y, 80)
                self.shop_slots.append(slot)
        
        # 升级按钮
        self.upgrade_crucible_btn = Button(800, 100, 180, 50, "升级坩埚", GOLD, YELLOW, BLACK)
        self.upgrade_heat_btn = Button(800, 160, 180, 50, "升级火候", RED, (255, 100, 100), WHITE)
        self.upgrade_stir_btn = Button(800, 220, 180, 50, "升级搅拌", ORANGE, YELLOW, BLACK)
        
        # 每日摘要界面
        self.next_day_button = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100,
            200, 50, "下一天", GREEN, (100, 255, 100), BLACK
        )
        
        # 游戏结束界面
        self.restart_button = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50,
            200, 50, "重新开始", GREEN, (100, 255, 100), BLACK
        )
        self.game_quit_button = Button(
            SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 120,
            200, 50, "退出", GRAY, DARK_GRAY, BLACK
        )
    
    def _update_material_slots(self):
        """更新材料槽位显示"""
        available_materials = self.game_state.inventory.get_available_materials()
        
        # 清空所有槽位
        for slot in self.material_slots:
            slot.clear()
        
        # 填充材料
        for i, (mat_id, quantity) in enumerate(available_materials):
            if i < len(self.material_slots):
                material = get_material(mat_id)
                if material:
                    self.material_slots[i].set_item(mat_id, quantity, material.color)
                    if mat_id == self.selected_material:
                        self.material_slots[i].is_selected = True
    
    def _update_cauldron_slots(self):
        """更新坩埚槽位显示"""
        ingredients = self.game_state.cauldron_ingredients
        max_slots = self.game_state.upgrade_system.get_material_slots()
        
        for i, slot in enumerate(self.cauldron_slots):
            if i < len(ingredients):
                mat_id = ingredients[i]
                material = get_material(mat_id)
                if material:
                    slot.set_item(mat_id, 1, material.color)
            else:
                slot.clear()
            
            # 禁用超过最大槽位的
            if i >= max_slots:
                slot.color = DARK_GRAY
    
    def _update_ui_text(self):
        """更新UI文本"""
        self.gold_label.set_text(f"金币: {self.game_state.gold}")
        
        satisfaction = self.game_state.satisfaction
        self.satisfaction_label.set_text(f"满意度: {int(satisfaction)}%")
        
        # 更新满意度条颜色
        if satisfaction >= 70:
            self.satisfaction_bar.bar_color = GREEN
        elif satisfaction >= 40:
            self.satisfaction_bar.bar_color = YELLOW
        else:
            self.satisfaction_bar.bar_color = RED
        
        self.satisfaction_bar.set_value(satisfaction)
        
        self.day_label.set_text(f"第 {self.game_state.day} 天")
        
        # 更新时间显示
        time_left = self.game_state.day_timer
        minutes = int(time_left // 60)
        seconds = int(time_left % 60)
        self.time_label.set_text(f"时间: {minutes}:{seconds:02d}")
        
        # 更新火候和搅拌
        self.heat_label.set_text(f"火候: {int(self.game_state.cauldron_heat)}")
        self.heat_bar.set_value(self.game_state.cauldron_heat)
        self.stir_label.set_text(f"搅拌次数: {self.game_state.cauldron_stirs}")
    
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            # 消息弹窗事件
            if self.message_popup.is_visible:
                self.message_popup.handle_event(event)
                continue
            
            # 根据游戏阶段处理事件
            if self.game_phase == "menu":
                self._handle_menu_events(event)
            
            elif self.game_phase == "playing":
                self._handle_playing_events(event)
            
            elif self.game_phase == "recipe_book":
                self._handle_recipe_book_events(event)
            
            elif self.game_phase == "shop":
                self._handle_shop_events(event)
            
            elif self.game_phase == "day_summary":
                self._handle_day_summary_events(event)
            
            elif self.game_phase == "game_over":
                self._handle_game_over_events(event)
    
    def _handle_menu_events(self, event: pygame.event.Event):
        """处理菜单事件"""
        if self.start_button.handle_event(event):
            self._start_game()
        
        if self.quit_button.handle_event(event):
            self.running = False
    
    def _handle_playing_events(self, event: pygame.event.Event):
        """处理游戏中事件"""
        # 火候控制
        if self.heat_up_button.handle_event(event):
            self.game_state.adjust_heat(10.0)
        
        if self.heat_down_button.handle_event(event):
            self.game_state.adjust_heat(-10.0)
        
        # 搅拌
        if self.stir_button.handle_event(event):
            self.game_state.stir()
        
        # 酿造
        if self.brew_button.handle_event(event):
            self._brew_potion()
        
        # 重置坩埚
        if self.reset_button.handle_event(event):
            self._reset_cauldron()
        
        # 材料槽位点击
        for i, slot in enumerate(self.material_slots):
            if slot.handle_event(event) and slot.item_id:
                if self.selected_material == slot.item_id:
                    # 取消选中
                    self.selected_material = None
                    slot.is_selected = False
                else:
                    # 添加到坩埚
                    if self.game_state.add_ingredient(slot.item_id):
                        self.recipe_book.record_attempt(self.game_state.cauldron_ingredients)
                    self.selected_material = None
        
        # 坩埚槽位点击（移除材料）
        for i, slot in enumerate(self.cauldron_slots):
            if slot.handle_event(event) and slot.item_id:
                self.game_state.remove_ingredient(i)
        
        # 配方书按钮
        if self.recipe_book_button.handle_event(event):
            self.game_phase = "recipe_book"
        
        # 商店按钮
        if self.shop_button.handle_event(event):
            self.game_phase = "shop"
        
        # 暂停按钮
        if self.pause_button.handle_event(event):
            self.game_state.is_paused = not self.game_state.is_paused
    
    def _handle_recipe_book_events(self, event: pygame.event.Event):
        """处理配方书事件"""
        if self.recipe_back_button.handle_event(event):
            self.game_phase = "playing"
    
    def _handle_shop_events(self, event: pygame.event.Event):
        """处理商店事件"""
        if self.shop_back_button.handle_event(event):
            self.game_phase = "playing"
        
        # 升级按钮
        if self.upgrade_crucible_btn.handle_event(event):
            success, cost, remaining, msg = self.game_state.upgrade_system.upgrade_crucible(self.game_state.gold)
            if success:
                self.game_state.gold = remaining
                self.message_popup.show("成功!", f"坩埚升级成功!\n花费: {cost} 金币")
            else:
                self.message_popup.show("失败", msg)
        
        if self.upgrade_heat_btn.handle_event(event):
            success, cost, remaining, msg = self.game_state.upgrade_system.upgrade_heat(self.game_state.gold)
            if success:
                self.game_state.gold = remaining
                self.message_popup.show("成功!", f"火候控制升级成功!\n花费: {cost} 金币")
            else:
                self.message_popup.show("失败", msg)
        
        if self.upgrade_stir_btn.handle_event(event):
            success, cost, remaining, msg = self.game_state.upgrade_system.upgrade_stir(self.game_state.gold)
            if success:
                self.game_state.gold = remaining
                self.message_popup.show("成功!", f"搅拌升级成功!\n花费: {cost} 金币")
            else:
                self.message_popup.show("失败", msg)
        
        # 购买材料
        all_materials = get_all_materials()
        for i, slot in enumerate(self.shop_slots):
            if i < len(all_materials):
                mat = all_materials[i]
                if slot.handle_event(event):
                    # 尝试购买
                    price = self.game_state.inventory.get_material_price(mat.id)
                    if self.game_state.gold >= price:
                        self.game_state.gold -= price
                        self.game_state.inventory.add_material(mat.id)
                        self.message_popup.show("购买成功!", f"购买了 {mat.name}\n花费: {price} 金币")
                    else:
                        self.message_popup.show("失败", "金币不足!")
    
    def _handle_day_summary_events(self, event: pygame.event.Event):
        """处理每日摘要事件"""
        if self.next_day_button.handle_event(event):
            self.game_state.start_new_day()
            self.game_phase = "playing"
    
    def _handle_game_over_events(self, event: pygame.event.Event):
        """处理游戏结束事件"""
        if self.restart_button.handle_event(event):
            self._restart_game()
        
        if self.game_quit_button.handle_event(event):
            self.running = False
    
    def _brew_potion(self):
        """酿造药水"""
        ingredients = self.game_state.cauldron_ingredients
        
        if len(ingredients) < 2:
            self.message_popup.show("失败", "需要至少2种材料!")
            return
        
        # 检查配方
        potion_id = get_potion_from_ingredients(ingredients)
        
        if not potion_id:
            # 配方失败
            self.message_popup.show("失败", "配方无效!\n请尝试不同的材料组合。")
            self.game_state.add_satisfaction(-2)
            self._reset_cauldron()
            return
        
        # 获取药水信息
        potion = get_potion(potion_id)
        if not potion:
            return
        
        # 计算品质
        heat = self.game_state.cauldron_heat
        stirs = self.game_state.cauldron_stirs
        quality = calculate_potion_quality(potion, heat, stirs)
        quality_level = get_quality_level(quality)
        final_value = calculate_final_value(potion, quality)
        
        # 发现配方
        is_new_discovery = self.recipe_book.discover_potion(potion_id)
        
        # 添加到库存
        self.game_state.inventory.add_potion(potion_id)
        
        # 检查是否匹配当前订单
        order = None
        if self.game_state.order_manager.get_order_count() > 0:
            order = self.game_state.order_manager.get_order(0)
        
        if order and order.potion_id == potion_id:
            # 完成订单
            satisfaction_change = SATISFACTION_SUCCESS
            if quality >= 0.8:
                satisfaction_change += 3
            
            payment = self.game_state.order_manager.complete_order(
                order, quality, satisfaction_change
            )
            self.game_state.add_gold(payment)
            self.game_state.add_satisfaction(satisfaction_change)
            
            # 品质中文翻译
            quality_cn = {
                "Perfect": "完美",
                "Excellent": "优秀",
                "Good": "良好",
                "Fair": "一般",
                "Poor": "低劣"
            }.get(quality_level, quality_level)
            
            msg = f"订单完成!\n药水: {potion.name}\n品质: {quality_cn}\n报酬: {payment} 金币"
            if is_new_discovery:
                msg += "\n发现新配方!"
            self.message_popup.show("成功!", msg)
        else:
            # 没有匹配的订单，只是制作了药水
            quality_cn = {
                "Perfect": "完美",
                "Excellent": "优秀",
                "Good": "良好",
                "Fair": "一般",
                "Poor": "低劣"
            }.get(quality_level, quality_level)
            
            msg = f"药水制作成功!\n{potion.name}\n品质: {quality_cn}\n价值: {final_value} 金币"
            if is_new_discovery:
                msg += "\n发现新配方!"
            self.message_popup.show("成功!", msg)
        
        # 重置坩埚
        self._reset_cauldron()
    
    def _reset_cauldron(self):
        """重置坩埚"""
        # 将材料放回库存
        ingredients = self.game_state.cauldron_ingredients.copy()
        for mat_id in ingredients:
            self.game_state.inventory.add_material(mat_id)
        
        # 重置状态
        self.game_state.reset_cauldron()
        self.selected_material = None
    
    def _start_game(self):
        """开始新游戏"""
        self.game_state = GameState()
        self.recipe_book = RecipeBook()
        self.selected_material = None
        self.game_phase = "playing"
        
        # 生成初始订单
        for _ in range(2):
            self.game_state.order_manager.generate_order()
        
        # 生成初始顾客
        for _ in range(2):
            self.game_state.customer_manager.spawn_customer()
    
    def _restart_game(self):
        """重新开始游戏"""
        self._start_game()
    
    def _update_game(self, delta_time: float):
        """更新游戏状态"""
        if self.game_phase != "playing" or self.game_state.is_paused:
            return
        
        # 更新每日计时器
        if self.game_state.update_day_timer(delta_time):
            # 一天结束
            self.game_phase = "day_summary"
            return
        
        # 更新订单计时器
        timed_out_orders = self.game_state.order_manager.update_orders(delta_time)
        for order in timed_out_orders:
            self.game_state.order_manager.fail_order(order, SATISFACTION_FAIL)
            self.game_state.add_satisfaction(SATISFACTION_FAIL)
        
        # 更新顾客
        left_customers = self.game_state.customer_manager.update_customers(delta_time)
        for customer in left_customers:
            self.game_state.add_satisfaction(customer.satisfaction_change)
        
        # 随机生成新订单
        if (self.game_state.order_manager.get_order_count() < 
            self.game_state.order_manager.max_active_orders):
            if pygame.time.get_ticks() % 5000 < 20:  # 每5秒有机会生成
                self.game_state.order_manager.generate_order()
        
        # 检查游戏结束
        is_over, reason = self.game_state.check_game_over()
        if is_over:
            self.game_state.game_over(reason)
            self.game_phase = "game_over"
    
    def _draw(self):
        """绘制游戏"""
        # 清空屏幕
        self.screen.fill(WORKSHOP_BG)
        
        if self.game_phase == "menu":
            self._draw_menu()
        elif self.game_phase == "playing":
            self._draw_playing()
        elif self.game_phase == "recipe_book":
            self._draw_recipe_book()
        elif self.game_phase == "shop":
            self._draw_shop()
        elif self.game_phase == "day_summary":
            self._draw_day_summary()
        elif self.game_phase == "game_over":
            self._draw_game_over()
        
        # 绘制消息弹窗（在最上层）
        self.message_popup.draw(self.screen)
        
        # 更新显示
        pygame.display.flip()
    
    def _draw_menu(self):
        """绘制主菜单"""
        # 背景
        self.screen.fill((30, 30, 60))
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 64)
        except:
            title_font = pygame.font.SysFont('Arial', 64)
        
        title_surface = title_font.render("魔法药水工坊", True, GOLD)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=100)
        self.screen.blit(title_surface, title_rect)
        
        # 副标题
        try:
            sub_font = pygame.font.Font(None, 32)
        except:
            sub_font = pygame.font.SysFont('Arial', 32)
        
        sub_surface = sub_font.render("酿造 · 出售 · 致富!", True, WHITE)
        sub_rect = sub_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=180)
        self.screen.blit(sub_surface, sub_rect)
        
        # 按钮
        self.start_button.draw(self.screen)
        self.quit_button.draw(self.screen)
    
    def _draw_playing(self):
        """绘制游戏中界面"""
        # 绘制地板
        pygame.draw.rect(self.screen, FLOOR_COLOR, (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
        
        # 顶部状态栏
        pygame.draw.rect(self.screen, (220, 220, 200), (0, 0, SCREEN_WIDTH, 70))
        pygame.draw.line(self.screen, BLACK, (0, 70), (SCREEN_WIDTH, 70), 2)
        
        self.gold_label.draw(self.screen)
        self.satisfaction_label.draw(self.screen)
        self.satisfaction_bar.draw(self.screen)
        self.day_label.draw(self.screen)
        self.time_label.draw(self.screen)
        
        # 暂停提示
        if self.game_state.is_paused:
            try:
                pause_font = pygame.font.Font(None, 48)
            except:
                pause_font = pygame.font.SysFont('Arial', 48)
            
            pause_surface = pause_font.render("已暂停", True, RED)
            pause_rect = pause_surface.get_rect(center=(SCREEN_WIDTH // 2, 400))
            self.screen.blit(pause_surface, pause_rect)
        
        # 材料库存区域
        try:
            inv_font = pygame.font.Font(None, 24)
        except:
            inv_font = pygame.font.SysFont('Arial', 24)
        
        inv_label = inv_font.render("材料库存", True, BLACK)
        self.screen.blit(inv_label, (20, 60))
        
        # 绘制配料提示
        try:
            hint_font = pygame.font.Font(None, 18)
        except:
            hint_font = pygame.font.SysFont('Arial', 18)
        
        # 显示当前材料组合提示
        ingredients = self.game_state.cauldron_ingredients
        if ingredients:
            hint_text = f"已放入: {len(ingredients)} 种材料 (需要2-3种)"
        else:
            hint_text = "提示: 点击下方材料放入坩埚"
        
        hint_surface = hint_font.render(hint_text, True, PURPLE)
        self.screen.blit(hint_surface, (350, 95))
        
        # 显示订单需要的最佳火候和搅拌提示
        orders = self.game_state.order_manager.get_all_active_orders()
        if orders:
            first_order = orders[0]
            potion = get_potion(first_order.potion_id)
            if potion:
                order_hint = f"订单建议: 火候={potion.required_heat}, 搅拌={potion.required_stirs}次"
                order_hint_surface = hint_font.render(order_hint, True, BLUE)
                self.screen.blit(order_hint_surface, (350, 75))
        
        # 绘制材料槽位
        for slot in self.material_slots:
            slot.draw(self.screen)
        
        # 坩埚区域
        # 绘制坩埚底座
        pygame.draw.ellipse(self.screen, (80, 80, 80), 
                           (self.cauldron_rect.x, self.cauldron_rect.y + 150, 
                            self.cauldron_rect.width, 50))
        
        # 绘制坩埚本身
        pygame.draw.ellipse(self.screen, (60, 60, 80), self.cauldron_rect.inflate(-10, -10))
        pygame.draw.ellipse(self.screen, (80, 80, 100), self.cauldron_rect.inflate(-20, -30))
        
        # 绘制药水液体（根据火候变化颜色）
        heat = self.game_state.cauldron_heat
        if heat > 0:
            # 根据火候调整颜色
            r = min(255, 100 + int(heat * 1.5))
            g = max(0, 150 - int(heat))
            b = max(0, 200 - int(heat))
            
            # 绘制沸腾效果
            liquid_rect = self.cauldron_rect.inflate(-30, -50).move(0, 20)
            pygame.draw.ellipse(self.screen, (r, g, b), liquid_rect)
            
            # 绘制气泡
            import random
            for _ in range(3):
                bubble_x = liquid_rect.x + random.randint(10, liquid_rect.width - 20)
                bubble_y = liquid_rect.y + random.randint(10, liquid_rect.height - 20)
                pygame.draw.circle(self.screen, (255, 255, 255, 100),
                                  (bubble_x, bubble_y), 3)
        
        # 坩埚标签
        try:
            cauldron_font = pygame.font.Font(None, 28)
        except:
            cauldron_font = pygame.font.SysFont('Arial', 28)
        
        cauldron_label = cauldron_font.render("Cauldron", True, BLACK)
        self.screen.blit(cauldron_label, (self.cauldron_rect.centerx - 40, self.cauldron_rect.y - 40))
        
        # 坩埚槽位
        for slot in self.cauldron_slots:
            slot.draw(self.screen)
        
        # 火候控制
        self.heat_label.draw(self.screen)
        self.heat_bar.draw(self.screen)
        self.heat_up_button.draw(self.screen)
        self.heat_down_button.draw(self.screen)
        
        # 搅拌
        self.stir_button.draw(self.screen)
        self.stir_label.draw(self.screen)
        
        # 酿造和重置
        self.brew_button.draw(self.screen)
        self.reset_button.draw(self.screen)
        
        # 订单面板
        self._draw_orders()
        
        # 顾客面板
        self._draw_customers()
        
        # 右侧按钮
        self.recipe_book_button.draw(self.screen)
        self.shop_button.draw(self.screen)
        self.pause_button.draw(self.screen)
    
    def _draw_orders(self):
        """绘制订单面板"""
        # 面板背景
        pygame.draw.rect(self.screen, (220, 220, 200), 
                        (800, 80, 380, 300))
        pygame.draw.rect(self.screen, BLACK, (800, 80, 380, 300), 2)
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 28)
        except:
            title_font = pygame.font.SysFont('Arial', 28)
        
        title_surface = title_font.render("订单列表", True, BLACK)
        self.screen.blit(title_surface, (820, 90))
        
        # 绘制订单
        orders = self.game_state.order_manager.get_all_active_orders()
        
        try:
            order_font = pygame.font.Font(None, 20)
        except:
            order_font = pygame.font.SysFont('Arial', 20)
        
        for i, order in enumerate(orders):
            y = 130 + i * 80
            
            # 订单背景
            order_rect = pygame.Rect(810, y, 360, 70)
            pygame.draw.rect(self.screen, WHITE, order_rect)
            pygame.draw.rect(self.screen, order.get_urgency_color(), order_rect, 2)
            
            # 订单信息
            potion = get_potion(order.potion_id)
            potion_name = potion.name if potion else "未知"
            
            # 药水颜色指示
            color_rect = pygame.Rect(815, y + 5, 20, 20)
            pygame.draw.rect(self.screen, potion.color if potion else GRAY, color_rect)
            
            # 药水名称
            name_text = order_font.render(potion_name, True, BLACK)
            self.screen.blit(name_text, (845, y + 5))
            
            # 顾客名
            customer_text = order_font.render(f"顾客: {order.customer_name}", True, DARK_GRAY)
            self.screen.blit(customer_text, (815, y + 30))
            
            # 时间剩余
            time_text = order_font.render(f"剩余时间: {int(order.time_remaining)}秒", True, 
                                          order.get_urgency_color())
            self.screen.blit(time_text, (815, y + 50))
            
            # 价格
            value_text = order_font.render(f"价值: {order.potion_value}金币", True, GOLD)
            self.screen.blit(value_text, (950, y + 50))
            
            # 显示最佳火候和搅拌提示
            if potion and i == 0:
                hint_text = order_font.render(f"推荐: 火候{potion.required_heat}, 搅拌{potion.required_stirs}次", True, BLUE)
                self.screen.blit(hint_text, (815, y + 65))
        
        # 如果没有订单
        if not orders:
            no_order_text = order_font.render("暂无订单", True, GRAY)
            self.screen.blit(no_order_text, (820, 150))
    
    def _draw_customers(self):
        """绘制顾客面板"""
        # 面板背景
        pygame.draw.rect(self.screen, (230, 210, 180), 
                        (800, 400, 380, 200))
        pygame.draw.rect(self.screen, BLACK, (800, 400, 380, 200), 2)
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 28)
        except:
            title_font = pygame.font.SysFont('Arial', 28)
        
        title_surface = title_font.render("等待顾客", True, BLACK)
        self.screen.blit(title_surface, (820, 410))
        
        # 绘制顾客
        customers = self.game_state.customer_manager.customers
        
        try:
            cust_font = pygame.font.Font(None, 18)
        except:
            cust_font = pygame.font.SysFont('Arial', 18)
        
        # 心情中文翻译
        mood_cn = {
            "happy": "开心",
            "neutral": "一般",
            "impatient": "不耐烦",
            "angry": "生气"
        }
        
        for i, customer in enumerate(customers[:3]):  # 最多显示3个
            x = 820 + i * 120
            y = 450
            
            # 顾客头像背景
            head_rect = pygame.Rect(x, y, 80, 80)
            pygame.draw.ellipse(self.screen, customer.skin_color, head_rect)
            
            # 头发
            hair_rect = pygame.Rect(x, y, 80, 30)
            pygame.draw.ellipse(self.screen, customer.hair_color, hair_rect)
            
            # 衣服
            cloth_rect = pygame.Rect(x - 5, y + 60, 90, 30)
            pygame.draw.rect(self.screen, customer.clothing_color, cloth_rect)
            
            # 心情指示
            mood_color = customer.get_mood_color()
            pygame.draw.circle(self.screen, mood_color, (x + 70, y + 10), 8)
            
            # 名字
            name_text = cust_font.render(customer.name, True, BLACK)
            name_rect = name_text.get_rect(centerx=x + 40, y=y + 95)
            self.screen.blit(name_text, name_rect)
            
            # 心情文字
            mood_text = mood_cn.get(customer.mood, customer.mood)
            mood_surface = cust_font.render(mood_text, True, mood_color)
            mood_rect = mood_surface.get_rect(centerx=x + 40, y=y - 10)
            self.screen.blit(mood_surface, mood_rect)
        
        # 如果没有顾客
        if not customers:
            no_cust_text = cust_font.render("暂无顾客等待", True, GRAY)
            self.screen.blit(no_cust_text, (820, 480))
    
    def _draw_recipe_book(self):
        """绘制配方书"""
        # 背景
        self.screen.fill((240, 230, 210))
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 48)
        except:
            title_font = pygame.font.SysFont('Arial', 48)
        
        title_surface = title_font.render("配方书", True, BROWN)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=30)
        self.screen.blit(title_surface, title_rect)
        
        # 统计信息
        stats = self.recipe_book.get_discovery_stats()
        try:
            stats_font = pygame.font.Font(None, 24)
        except:
            stats_font = pygame.font.SysFont('Arial', 24)
        
        stats_text = f"已发现: {stats['discovered_recipes']}/{stats['total_recipes']} "
        stats_text += f"({stats['discovery_percentage']:.1f}%)"
        stats_surface = stats_font.render(stats_text, True, BLACK)
        self.screen.blit(stats_surface, (50, 100))
        
        # 获取所有配方
        recipes = self.recipe_book.get_all_recipes()
        discovered = self.recipe_book.get_discovered_recipes()
        undiscovered = self.recipe_book.get_undiscovered_recipes()
        
        try:
            recipe_font = pygame.font.Font(None, 20)
        except:
            recipe_font = pygame.font.SysFont('Arial', 20)
        
        # 绘制已发现的配方
        y = 140
        header_text = stats_font.render("已发现配方:", True, GREEN)
        self.screen.blit(header_text, (50, y))
        y += 40
        
        for pid, info in discovered.items():
            potion = info["potion"]
            
            # 配方框
            rect = pygame.Rect(50, y, 350, 80)
            pygame.draw.rect(self.screen, WHITE, rect)
            pygame.draw.rect(self.screen, potion.color, rect, 2)
            
            # 药水颜色
            color_rect = pygame.Rect(60, y + 10, 30, 30)
            pygame.draw.rect(self.screen, potion.color, color_rect)
            
            # 药水名称
            name_text = recipe_font.render(potion.name, True, BLACK)
            self.screen.blit(name_text, (100, y + 15))
            
            # 描述
            desc_text = recipe_font.render(potion.description, True, DARK_GRAY)
            self.screen.blit(desc_text, (100, y + 40))
            
            # 材料
            ing_text = "材料: "
            for ing in info["ingredients"]:
                ing_text += f"{ing.name}, "
            ing_text = ing_text.rstrip(", ")
            ing_surface = recipe_font.render(ing_text, True, BROWN)
            self.screen.blit(ing_surface, (100, y + 60))
            
            y += 90
            if y > SCREEN_HEIGHT - 200:
                break
        
        # 绘制未发现的配方（在右侧）
        y = 140
        undisc_header = stats_font.render("未发现配方:", True, RED)
        self.screen.blit(undisc_header, (450, y))
        y += 40
        
        for pid, info in list(undiscovered.items())[:8]:
            potion = info["potion"]
            
            # 配方框（灰色）
            rect = pygame.Rect(450, y, 350, 60)
            pygame.draw.rect(self.screen, (200, 200, 200), rect)
            pygame.draw.rect(self.screen, GRAY, rect, 2)
            
            # 未知药水
            quest_text = recipe_font.render("???", True, GRAY)
            self.screen.blit(quest_text, (460, y + 10))
            
            # 稀有度中文翻译
            rarity_cn = {
                "common": "普通",
                "uncommon": "稀有",
                "rare": "珍贵",
                "epic": "史诗",
                "legendary": "传说"
            }
            rarity_cn_text = rarity_cn.get(potion.rarity, potion.rarity)
            rarity_text = recipe_font.render(f"稀有度: {rarity_cn_text}", True, DARK_GRAY)
            self.screen.blit(rarity_text, (520, y + 10))
            
            # 部分发现信息
            if info["partial_ingredients"]:
                partial_text = "已知材料: "
                for ing in info["partial_ingredients"]:
                    partial_text += f"{ing.name}, "
                partial_text = partial_text.rstrip(", ")
                partial_surface = recipe_font.render(partial_text, True, BLUE)
                self.screen.blit(partial_surface, (460, y + 35))
            else:
                hint_text = recipe_font.render("提示: 尝试不同的材料组合!", True, DARK_GRAY)
                self.screen.blit(hint_text, (460, y + 35))
            
            y += 70
            if y > SCREEN_HEIGHT - 200:
                break
        
        # 返回按钮
        self.recipe_back_button.draw(self.screen)
    
    def _draw_shop(self):
        """绘制商店"""
        # 背景
        self.screen.fill((240, 220, 180))
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 48)
        except:
            title_font = pygame.font.SysFont('Arial', 48)
        
        title_surface = title_font.render("商店", True, GOLD)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=30)
        self.screen.blit(title_surface, title_rect)
        
        # 当前金币
        gold_text = f"当前金币: {self.game_state.gold}"
        try:
            gold_font = pygame.font.Font(None, 32)
        except:
            gold_font = pygame.font.SysFont('Arial', 32)
        
        gold_surface = gold_font.render(gold_text, True, GOLD)
        self.screen.blit(gold_surface, (50, 80))
        
        # 材料商店
        try:
            shop_font = pygame.font.Font(None, 22)
        except:
            shop_font = pygame.font.SysFont('Arial', 22)
        
        mat_header = shop_font.render("材料出售:", True, BLACK)
        self.screen.blit(mat_header, (50, 120))
        
        all_materials = get_all_materials()
        
        for i, material in enumerate(all_materials):
            if i >= 12:  # 最多显示12种
                break
            
            row = i // 4
            col = i % 4
            x = 50 + col * 280
            y = 160 + row * 130
            
            # 材料框
            rect = pygame.Rect(x, y, 260, 110)
            pygame.draw.rect(self.screen, WHITE, rect)
            pygame.draw.rect(self.screen, material.color, rect, 2)
            
            # 材料颜色
            color_rect = pygame.Rect(x + 10, y + 10, 40, 40)
            pygame.draw.rect(self.screen, material.color, color_rect)
            
            # 材料名称
            name_text = shop_font.render(material.name, True, BLACK)
            self.screen.blit(name_text, (x + 60, y + 15))
            
            # 描述
            desc_text = shop_font.render(material.description, True, DARK_GRAY)
            self.screen.blit(desc_text, (x + 10, y + 60))
            
            # 价格
            price = self.game_state.inventory.get_material_price(material.id)
            price_text = shop_font.render(f"价格: {price} 金币", True, GOLD)
            self.screen.blit(price_text, (x + 60, y + 35))
            
            # 当前库存
            stock = self.game_state.inventory.get_material_quantity(material.id)
            stock_text = shop_font.render(f"库存: {stock}", True, BLUE)
            self.screen.blit(stock_text, (x + 160, y + 35))
        
        # 升级部分
        upgrade_header = shop_font.render("设备升级:", True, BLACK)
        self.screen.blit(upgrade_header, (800, 80))
        
        # 显示升级信息
        upgrade_info = self.game_state.upgrade_system.get_upgrade_info()
        
        try:
            info_font = pygame.font.Font(None, 18)
        except:
            info_font = pygame.font.SysFont('Arial', 18)
        
        # 坩埚升级
        crucible_level = upgrade_info["crucible"]["level"] + 1
        crucible_max = upgrade_info["crucible"]["max_level"]
        crucible_text = info_font.render(f"Crucible: Lv.{crucible_level}/{crucible_max}", True, BLACK)
        self.screen.blit(crucible_text, (800, 110))
        
        crucible_cost = upgrade_info["crucible"]["cost"]
        if crucible_cost:
            cost_text = info_font.render(f"Next: {crucible_cost} gold", True, GOLD)
        else:
            cost_text = info_font.render("MAX LEVEL", True, GREEN)
        self.screen.blit(cost_text, (800, 130))
        
        # 火候升级
        heat_level = upgrade_info["heat"]["level"] + 1
        heat_max = upgrade_info["heat"]["max_level"]
        heat_text = info_font.render(f"Heat Control: Lv.{heat_level}/{heat_max}", True, BLACK)
        self.screen.blit(heat_text, (800, 170))
        
        heat_cost = upgrade_info["heat"]["cost"]
        if heat_cost:
            cost_text = info_font.render(f"Next: {heat_cost} gold", True, GOLD)
        else:
            cost_text = info_font.render("MAX LEVEL", True, GREEN)
        self.screen.blit(cost_text, (800, 190))
        
        # 搅拌升级
        stir_level = upgrade_info["stir"]["level"] + 1
        stir_max = upgrade_info["stir"]["max_level"]
        stir_text = info_font.render(f"Stirring: Lv.{stir_level}/{stir_max}", True, BLACK)
        self.screen.blit(stir_text, (800, 230))
        
        stir_cost = upgrade_info["stir"]["cost"]
        if stir_cost:
            cost_text = info_font.render(f"Next: {stir_cost} gold", True, GOLD)
        else:
            cost_text = info_font.render("MAX LEVEL", True, GREEN)
        self.screen.blit(cost_text, (800, 250))
        
        # 升级按钮
        self.upgrade_crucible_btn.draw(self.screen)
        self.upgrade_heat_btn.draw(self.screen)
        self.upgrade_stir_btn.draw(self.screen)
        
        # 返回按钮
        self.shop_back_button.draw(self.screen)
    
    def _draw_day_summary(self):
        """绘制每日摘要"""
        # 背景
        self.screen.fill((30, 30, 50))
        
        try:
            title_font = pygame.font.Font(None, 48)
            header_font = pygame.font.Font(None, 32)
            stat_font = pygame.font.Font(None, 28)
        except:
            title_font = pygame.font.SysFont('Arial', 48)
            header_font = pygame.font.SysFont('Arial', 32)
            stat_font = pygame.font.SysFont('Arial', 28)
        
        # 标题
        title_text = f"第 {self.game_state.day} 天 摘要"
        title_surface = title_font.render(title_text, True, GOLD)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=50)
        self.screen.blit(title_surface, title_rect)
        
        # 获取每日统计
        stats = self.game_state.get_statistics()
        order_summary = self.game_state.order_manager.get_daily_summary()
        
        # 订单统计
        order_header = header_font.render("订单统计:", True, WHITE)
        self.screen.blit(order_header, (100, 150))
        
        completed_text = stat_font.render(f"已完成: {order_summary['completed']}", True, GREEN)
        self.screen.blit(completed_text, (100, 200))
        
        failed_text = stat_font.render(f"已失败: {order_summary['failed']}", True, RED)
        self.screen.blit(failed_text, (100, 240))
        
        # 金币统计
        gold_header = header_font.render("财务统计:", True, WHITE)
        self.screen.blit(gold_header, (400, 150))
        
        earned_text = stat_font.render(f"今日收入: {order_summary['total_gold']} 金币", True, GOLD)
        self.screen.blit(earned_text, (400, 200))
        
        current_text = stat_font.render(f"当前金币: {stats['current_gold']}", True, GOLD)
        self.screen.blit(current_text, (400, 240))
        
        # 满意度
        satisfaction_header = header_font.render("顾客满意度:", True, WHITE)
        self.screen.blit(satisfaction_header, (700, 150))
        
        satisfaction_text = stat_font.render(f"{int(stats['current_satisfaction'])}%", True, 
                                             GREEN if stats['current_satisfaction'] >= 70 else 
                                             YELLOW if stats['current_satisfaction'] >= 40 else RED)
        self.screen.blit(satisfaction_text, (700, 200))
        
        # 总体统计
        total_header = header_font.render("总体统计:", True, WHITE)
        self.screen.blit(total_header, (100, 350))
        
        total_days = stat_font.render(f"总天数: {stats['total_days']}", True, WHITE)
        self.screen.blit(total_days, (100, 400))
        
        total_completed = stat_font.render(f"总完成订单: {stats['total_orders_completed']}", True, GREEN)
        self.screen.blit(total_completed, (100, 440))
        
        total_failed = stat_font.render(f"总失败订单: {stats['total_orders_failed']}", True, RED)
        self.screen.blit(total_failed, (100, 480))
        
        total_gold = stat_font.render(f"总收入金币: {stats['total_gold_earned']}", True, GOLD)
        self.screen.blit(total_gold, (100, 520))
        
        # 配方发现统计
        recipe_stats = self.recipe_book.get_discovery_stats()
        recipe_text = stat_font.render(
            f"已发现配方: {recipe_stats['discovered_recipes']}/{recipe_stats['total_recipes']}",
            True, PURPLE
        )
        self.screen.blit(recipe_text, (100, 560))
        
        # 下一天按钮
        self.next_day_button.draw(self.screen)
    
    def _draw_game_over(self):
        """绘制游戏结束"""
        # 背景
        self.screen.fill((40, 20, 20))
        
        try:
            title_font = pygame.font.Font(None, 64)
            reason_font = pygame.font.Font(None, 32)
            stat_font = pygame.font.Font(None, 28)
        except:
            title_font = pygame.font.SysFont('Arial', 64)
            reason_font = pygame.font.SysFont('Arial', 32)
            stat_font = pygame.font.SysFont('Arial', 28)
        
        # 标题
        title_surface = title_font.render("游戏结束", True, RED)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=80)
        self.screen.blit(title_surface, title_rect)
        
        # 原因
        reason_text = self.game_state.game_over_reason
        reason_surface = reason_font.render(reason_text, True, WHITE)
        reason_rect = reason_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=180)
        self.screen.blit(reason_surface, reason_rect)
        
        # 最终统计
        stats = self.game_state.get_statistics()
        recipe_stats = self.recipe_book.get_discovery_stats()
        
        stat_header = reason_font.render("最终统计:", True, GOLD)
        self.screen.blit(stat_header, (SCREEN_WIDTH // 2 - 60, 250))
        
        stats_text = [
            f"生存天数: {stats['total_days']}",
            f"完成订单: {stats['total_orders_completed']}",
            f"失败订单: {stats['total_orders_failed']}",
            f"总收入: {stats['total_gold_earned']} 金币",
            f"最高日收入: {stats['highest_day_gold']} 金币",
            f"发现配方: {recipe_stats['discovered_recipes']}/{recipe_stats['total_recipes']}"
        ]
        
        y = 300
        for text in stats_text:
            text_surface = stat_font.render(text, True, WHITE)
            text_rect = text_surface.get_rect(centerx=SCREEN_WIDTH // 2)
            text_rect.y = y
            self.screen.blit(text_surface, text_rect)
            y += 40
        
        # 按钮
        self.restart_button.draw(self.screen)
        self.game_quit_button.draw(self.screen)
    
    def run(self):
        """运行游戏"""
        while self.running:
            # 计算时间增量
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - self.last_update_time) / 1000.0
            self.last_update_time = current_time
            
            # 限制delta_time
            delta_time = min(delta_time, 0.1)
            
            # 处理事件
            self._handle_events()
            
            # 更新游戏
            self._update_game(delta_time)
            
            # 更新UI显示
            self._update_material_slots()
            self._update_cauldron_slots()
            self._update_ui_text()
            
            # 绘制
            self._draw()
            
            # 控制帧率
            self.clock.tick(FPS)
        
        # 退出
        pygame.quit()
        sys.exit()


def main():
    """主函数"""
    game = MagicPotionShop()
    game.run()


if __name__ == "__main__":
    main()
