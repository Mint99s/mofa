# UI元素定义

import pygame
from typing import Tuple, Optional, Callable, List
import sys
import os

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    WHITE, BLACK, GRAY, DARK_GRAY, GOLD, RED, GREEN, BLUE, YELLOW,
    SCREEN_WIDTH, SCREEN_HEIGHT
)


class Button:
    """按钮类"""
    
    def __init__(self, x: int, y: int, width: int, height: int, text: str = "",
                 color: Tuple[int, int, int] = GRAY,
                 hover_color: Tuple[int, int, int] = DARK_GRAY,
                 text_color: Tuple[int, int, int] = BLACK,
                 font_size: int = 24,
                 callback: Optional[Callable] = None,
                 border_radius: int = 10):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.text_color = text_color
        self.font_size = font_size
        self.callback = callback
        self.border_radius = border_radius
        
        # 按钮状态
        self.is_hovered = False
        self.is_clicked = False
        self.is_enabled = True
        
        # 字体（延迟初始化）
        self.font = None
        self._init_font()
    
    def _init_font(self):
        """初始化字体"""
        try:
            self.font = pygame.font.Font(None, self.font_size)
        except:
            self.font = pygame.font.SysFont('Arial', self.font_size)
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """处理事件"""
        if not self.is_enabled:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
            self.current_color = self.hover_color if self.is_hovered else self.color
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                self.is_clicked = True
                return True
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.is_clicked:
                self.is_clicked = False
                if self.rect.collidepoint(event.pos):
                    if self.callback:
                        self.callback()
                    return True
        
        return False
    
    def draw(self, surface: pygame.Surface):
        """绘制按钮"""
        # 绘制按钮背景
        pygame.draw.rect(surface, self.current_color, self.rect, border_radius=self.border_radius)
        
        # 绘制边框（点击时）
        if self.is_clicked:
            pygame.draw.rect(surface, BLACK, self.rect, 3, border_radius=self.border_radius)
        
        # 绘制文字
        if self.text and self.font:
            text_surface = self.font.render(self.text, True, self.text_color)
            text_rect = text_surface.get_rect(center=self.rect.center)
            surface.blit(text_surface, text_rect)
    
    def set_enabled(self, enabled: bool):
        """设置是否启用"""
        self.is_enabled = enabled
        if not enabled:
            self.current_color = (GRAY[0] // 2, GRAY[1] // 2, GRAY[2] // 2)
        else:
            self.current_color = self.hover_color if self.is_hovered else self.color


class Label:
    """标签类"""
    
    def __init__(self, x: int, y: int, text: str = "",
                 font_size: int = 24,
                 color: Tuple[int, int, int] = BLACK,
                 background: Optional[Tuple[int, int, int]] = None):
        self.x = x
        self.y = y
        self.text = text
        self.font_size = font_size
        self.color = color
        self.background = background
        
        # 字体
        try:
            self.font = pygame.font.Font(None, font_size)
        except:
            self.font = pygame.font.SysFont('Arial', font_size)
        
        self._update_surface()
    
    def _update_surface(self):
        """更新文本表面"""
        self.text_surface = self.font.render(self.text, True, self.color)
        self.rect = self.text_surface.get_rect(topleft=(self.x, self.y))
    
    def set_text(self, text: str):
        """设置文本"""
        self.text = text
        self._update_surface()
    
    def draw(self, surface: pygame.Surface):
        """绘制标签"""
        if self.background:
            pygame.draw.rect(surface, self.background, self.rect)
        surface.blit(self.text_surface, self.rect)


class ProgressBar:
    """进度条类"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 min_value: float = 0.0, max_value: float = 100.0,
                 initial_value: float = 0.0,
                 bar_color: Tuple[int, int, int] = GREEN,
                 bg_color: Tuple[int, int, int] = DARK_GRAY,
                 border_color: Tuple[int, int, int] = BLACK):
        self.rect = pygame.Rect(x, y, width, height)
        self.min_value = min_value
        self.max_value = max_value
        self.current_value = initial_value
        self.bar_color = bar_color
        self.bg_color = bg_color
        self.border_color = border_color
    
    def set_value(self, value: float):
        """设置当前值"""
        self.current_value = max(self.min_value, min(self.max_value, value))
    
    def get_percentage(self) -> float:
        """获取百分比"""
        if self.max_value == self.min_value:
            return 0.0
        return (self.current_value - self.min_value) / (self.max_value - self.min_value)
    
    def draw(self, surface: pygame.Surface, show_text: bool = True, font_size: int = 16):
        """绘制进度条"""
        # 绘制背景
        pygame.draw.rect(surface, self.bg_color, self.rect)
        
        # 绘制填充条
        percentage = self.get_percentage()
        fill_width = int(self.rect.width * percentage)
        if fill_width > 0:
            fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
            pygame.draw.rect(surface, self.bar_color, fill_rect)
        
        # 绘制边框
        pygame.draw.rect(surface, self.border_color, self.rect, 2)
        
        # 绘制文字
        if show_text:
            try:
                font = pygame.font.Font(None, font_size)
            except:
                font = pygame.font.SysFont('Arial', font_size)
            
            text = f"{int(self.current_value)}/{int(self.max_value)}"
            text_surface = font.render(text, True, WHITE)
            text_rect = text_surface.get_rect(center=self.rect.center)
            surface.blit(text_surface, text_rect)


class InventorySlot:
    """库存槽位"""
    
    def __init__(self, x: int, y: int, size: int = 50,
                 item_id: str = "", quantity: int = 0,
                 color: Tuple[int, int, int] = GRAY):
        self.rect = pygame.Rect(x, y, size, size)
        self.size = size
        self.item_id = item_id
        self.quantity = quantity
        self.color = color
        self.is_hovered = False
        self.is_selected = False
    
    def set_item(self, item_id: str, quantity: int = 1, color: Tuple[int, int, int] = GRAY):
        """设置物品"""
        self.item_id = item_id
        self.quantity = quantity
        self.color = color
    
    def clear(self):
        """清空槽位"""
        self.item_id = ""
        self.quantity = 0
        self.color = GRAY
    
    def handle_event(self, event: pygame.event.Event) -> bool:
        """处理事件"""
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                return True
        
        return False
    
    def draw(self, surface: pygame.Surface, show_quantity: bool = True):
        """绘制槽位"""
        # 背景
        if self.is_selected:
            pygame.draw.rect(surface, GOLD, self.rect, 3)
        elif self.is_hovered and self.item_id:
            pygame.draw.rect(surface, YELLOW, self.rect, 2)
        else:
            pygame.draw.rect(surface, DARK_GRAY, self.rect, 1)
        
        # 内部填充（如果有物品）
        if self.item_id:
            inner_rect = pygame.Rect(
                self.rect.x + 4, self.rect.y + 4,
                self.rect.width - 8, self.rect.height - 8
            )
            pygame.draw.rect(surface, self.color, inner_rect)
            
            # 显示物品数量
            if show_quantity and self.quantity > 1:
                try:
                    font = pygame.font.Font(None, 18)
                except:
                    font = pygame.font.SysFont('Arial', 18)
                
                text = str(self.quantity)
                text_surface = font.render(text, True, WHITE)
                text_rect = text_surface.get_rect(
                    bottomright=(self.rect.right - 2, self.rect.bottom - 2)
                )
                surface.blit(text_surface, text_rect)


class Panel:
    """面板类"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 title: str = "",
                 bg_color: Tuple[int, int, int] = (200, 200, 200),
                 border_color: Tuple[int, int, int] = BLACK):
        self.rect = pygame.Rect(x, y, width, height)
        self.title = title
        self.bg_color = bg_color
        self.border_color = border_color
        self.elements: List = []
    
    def add_element(self, element):
        """添加元素"""
        self.elements.append(element)
    
    def handle_event(self, event: pygame.event.Event):
        """处理事件"""
        for element in self.elements:
            if hasattr(element, 'handle_event'):
                element.handle_event(event)
    
    def draw(self, surface: pygame.Surface):
        """绘制面板"""
        # 背景
        pygame.draw.rect(surface, self.bg_color, self.rect)
        
        # 边框
        pygame.draw.rect(surface, self.border_color, self.rect, 3)
        
        # 标题
        if self.title:
            try:
                font = pygame.font.Font(None, 28)
            except:
                font = pygame.font.SysFont('Arial', 28)
            
            title_surface = font.render(self.title, True, BLACK)
            title_rect = title_surface.get_rect(
                centerx=self.rect.centerx,
                top=self.rect.top + 10
            )
            surface.blit(title_surface, title_rect)
        
        # 绘制所有元素
        for element in self.elements:
            if hasattr(element, 'draw'):
                element.draw(surface)


class MessagePopup:
    """消息弹窗"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 title: str = "", message: str = "",
                 button_text: str = "OK"):
        self.rect = pygame.Rect(x, y, width, height)
        self.title = title
        self.message = message
        self.is_visible = False
        
        # OK按钮
        self.ok_button = Button(
            x + width // 2 - 50, y + height - 60,
            100, 40, button_text,
            GOLD, YELLOW, BLACK,
            callback=self.hide
        )
    
    def show(self, title: str = "", message: str = ""):
        """显示弹窗"""
        if title:
            self.title = title
        if message:
            self.message = message
        self.is_visible = True
    
    def hide(self):
        """隐藏弹窗"""
        self.is_visible = False
    
    def handle_event(self, event: pygame.event.Event):
        """处理事件"""
        if self.is_visible:
            self.ok_button.handle_event(event)
    
    def draw(self, surface: pygame.Surface):
        """绘制弹窗"""
        if not self.is_visible:
            return
        
        # 半透明背景遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        surface.blit(overlay, (0, 0))
        
        # 弹窗背景
        pygame.draw.rect(surface, (240, 240, 240), self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 4)
        
        # 标题
        try:
            title_font = pygame.font.Font(None, 32)
            message_font = pygame.font.Font(None, 24)
        except:
            title_font = pygame.font.SysFont('Arial', 32)
            message_font = pygame.font.SysFont('Arial', 24)
        
        title_surface = title_font.render(self.title, True, BLACK)
        title_rect = title_surface.get_rect(
            centerx=self.rect.centerx,
            top=self.rect.top + 20
        )
        surface.blit(title_surface, title_rect)
        
        # 消息（自动换行）
        words = self.message.split(' ')
        lines = []
        current_line = ""
        max_width = self.rect.width - 40
        
        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            test_surface = message_font.render(test_line, True, BLACK)
            if test_surface.get_width() <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        # 绘制各行
        y_start = self.rect.top + 70
        for i, line in enumerate(lines):
            line_surface = message_font.render(line, True, BLACK)
            line_rect = line_surface.get_rect(
                centerx=self.rect.centerx,
                top=y_start + i * 30
            )
            surface.blit(line_surface, line_rect)
        
        # 绘制按钮
        self.ok_button.draw(surface)
