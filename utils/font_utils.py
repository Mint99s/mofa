# 字体工具模块 - 解决中文乱码问题

import pygame
import sys
import os
from typing import Optional, List

def get_chinese_font_paths() -> List[str]:
    """获取Windows系统中常见的中文字体路径"""
    font_dirs = []
    
    if sys.platform == 'win32':
        windows_font_dir = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
        font_dirs.append(windows_font_dir)
        
        common_chinese_fonts = [
            'msyh.ttc',      # 微软雅黑
            'msyhbd.ttc',    # 微软雅黑 Bold
            'simhei.ttf',    # 黑体
            'simsun.ttc',    # 宋体
            'simkai.ttf',    # 楷体
            'simfang.ttf',   # 仿宋
            'STKAITI.TTF',   # 华文楷体
            'STSONG.TTF',    # 华文宋体
            'STHEITI.TTF',   # 华文黑体
        ]
        
        font_paths = []
        for font_dir in font_dirs:
            for font_name in common_chinese_fonts:
                font_path = os.path.join(font_dir, font_name)
                if os.path.exists(font_path):
                    font_paths.append(font_path)
        
        return font_paths
    
    return []

def get_chinese_font(size: int) -> pygame.font.Font:
    """
    获取支持中文的字体
    优先尝试系统中文字体，如果都失败则回退到默认字体
    """
    if sys.platform == 'win32':
        font_paths = get_chinese_font_paths()
        for font_path in font_paths:
            try:
                return pygame.font.Font(font_path, size)
            except:
                continue
    
    try:
        return pygame.font.Font(None, size)
    except:
        try:
            return pygame.font.SysFont('Arial', size)
        except:
            return pygame.font.SysFont(None, size)
