# PNG素材生成脚本
# 使用Pillow库生成游戏所需的所有PNG图像

import os
from typing import Tuple, List

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    print("Please install Pillow: pip install Pillow")
    exit(1)

# 配置
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(ASSETS_DIR, exist_ok=True)

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
GOLD = (255, 215, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
LIME = (0, 255, 0)
VIOLET = (148, 0, 211)
TEAL = (0, 128, 128)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (205, 133, 63)
SKY_BLUE = (135, 206, 235)
TRANSPARENT = (0, 0, 0, 0)


def create_transparent_image(width: int, height: int) -> Image.Image:
    """创建透明背景图像"""
    return Image.new('RGBA', (width, height), TRANSPARENT)


def draw_potion_bottle(draw: ImageDraw.ImageDraw, width: int, height: int, 
                       liquid_color: Tuple[int, int, int],
                       label_text: str = "") -> None:
    """绘制药水瓶"""
    # 瓶身主体
    body_left = width // 4
    body_right = width - width // 4
    body_top = height // 4
    body_bottom = height - height // 8
    
    # 瓶身轮廓
    draw.ellipse([body_left - 5, body_top, body_right + 5, body_bottom], 
                 fill=(200, 230, 255, 100), outline=(150, 200, 230, 200))
    
    # 液体
    liquid_height = int((body_bottom - body_top) * 0.7)
    liquid_top = body_bottom - liquid_height
    draw.ellipse([body_left, liquid_top, body_right, body_bottom],
                 fill=liquid_color + (200,), outline=liquid_color + (255,))
    
    # 液面光泽
    draw.ellipse([body_left + 10, liquid_top + 5, body_right - 10, liquid_top + 15],
                 fill=(255, 255, 255, 80))
    
    # 瓶颈
    neck_left = width // 2 - 15
    neck_right = width // 2 + 15
    neck_top = height // 8
    neck_bottom = body_top
    draw.rectangle([neck_left, neck_top, neck_right, neck_bottom],
                   fill=(220, 240, 255, 150), outline=(180, 210, 240, 200))
    
    # 瓶塞
    cork_left = width // 2 - 12
    cork_right = width // 2 + 12
    cork_top = height // 16
    cork_bottom = neck_top
    draw.rectangle([cork_left, cork_top, cork_right, cork_bottom],
                   fill=(180, 120, 60, 255), outline=(140, 90, 40, 255))
    
    # 标签
    if label_text:
        label_left = body_left + 5
        label_right = body_right - 5
        label_top = body_top + 10
        label_bottom = body_top + 30
        draw.rectangle([label_left, label_top, label_right, label_bottom],
                      fill=(240, 230, 210, 255), outline=(180, 160, 120, 255))


def draw_material_ball(draw: ImageDraw.ImageDraw, width: int, height: int,
                       color: Tuple[int, int, int],
                       material_type: str = "generic") -> None:
    """绘制材料图标"""
    center_x = width // 2
    center_y = height // 2
    radius = min(width, height) // 3
    
    if material_type == "herb":
        # 叶子形状
        draw.ellipse([center_x - radius, center_y - radius - 10, 
                      center_x + radius, center_y + radius],
                     fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 茎
        draw.line([center_x, center_y + radius, center_x, center_y + radius + 10],
                  fill=(34, 139, 34, 255), width=3)
    
    elif material_type == "mushroom":
        # 蘑菇帽
        draw.ellipse([center_x - radius, center_y - radius,
                      center_x + radius, center_y],
                     fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 蘑菇柄
        draw.rectangle([center_x - radius // 3, center_y,
                        center_x + radius // 3, center_y + radius],
                      fill=(240, 240, 240, 255), outline=(180, 180, 180, 255))
        # 斑点
        draw.ellipse([center_x - radius // 2, center_y - radius // 2,
                      center_x - radius // 2 + 8, center_y - radius // 2 + 8],
                     fill=(255, 255, 255, 255))
        draw.ellipse([center_x + radius // 4, center_y - radius // 2,
                      center_x + radius // 4 + 6, center_y - radius // 2 + 6],
                     fill=(255, 255, 255, 255))
    
    elif material_type == "crystal":
        # 晶体形状
        points = [
            (center_x, center_y - radius),
            (center_x + radius, center_y),
            (center_x + radius // 2, center_y + radius),
            (center_x - radius // 2, center_y + radius),
            (center_x - radius, center_y)
        ]
        draw.polygon(points, fill=color + (220,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 光泽
        draw.line([center_x - radius // 2, center_y - radius // 2,
                   center_x, center_y],
                  fill=(255, 255, 255, 150), width=2)
    
    elif material_type == "flower":
        # 花朵
        # 花瓣
        for i in range(5):
            angle = i * 72 - 90
            import math
            petal_x = center_x + int(radius * 0.6 * math.cos(math.radians(angle)))
            petal_y = center_y + int(radius * 0.6 * math.sin(math.radians(angle)))
            draw.ellipse([petal_x - radius // 3, petal_y - radius // 3,
                          petal_x + radius // 3, petal_y + radius // 3],
                        fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 花心
        draw.ellipse([center_x - radius // 4, center_y - radius // 4,
                      center_x + radius // 4, center_y + radius // 4],
                    fill=YELLOW + (255,), outline=(200, 180, 0, 255))
    
    elif material_type == "scale":
        # 鳞片
        points = [
            (center_x, center_y - radius),
            (center_x + radius, center_y + radius // 2),
            (center_x, center_y + radius),
            (center_x - radius, center_y + radius // 2)
        ]
        draw.polygon(points, fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 纹理
        draw.line([center_x, center_y - radius // 2, center_x, center_y + radius],
                  fill=(color[0] // 2, color[1] // 2, color[2] // 2, 200), width=2)
    
    elif material_type == "dust":
        # 粉末/光芒效果
        for i in range(8):
            angle = i * 45
            import math
            x = center_x + int(radius * 0.7 * math.cos(math.radians(angle)))
            y = center_y + int(radius * 0.7 * math.sin(math.radians(angle)))
            draw.ellipse([x - 4, y - 4, x + 4, y + 4],
                        fill=color + (200,))
        # 中心
        draw.ellipse([center_x - radius // 3, center_y - radius // 3,
                      center_x + radius // 3, center_y + radius // 3],
                    fill=color + (255,))
    
    elif material_type == "hair":
        # 毛发
        import math
        for i in range(5):
            start_x = center_x - 15 + i * 8
            draw.arc([start_x - 10, center_y - radius,
                      start_x + 10, center_y + radius],
                    90, 270, fill=color + (255,), width=3)
    
    elif material_type == "pearl":
        # 珍珠
        draw.ellipse([center_x - radius, center_y - radius,
                      center_x + radius, center_y + radius],
                    fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 光泽
        draw.ellipse([center_x - radius // 3, center_y - radius // 2,
                      center_x - radius // 6, center_y - radius // 3],
                    fill=(255, 255, 255, 180))
    
    elif material_type == "essence":
        # 精华/能量球
        draw.ellipse([center_x - radius, center_y - radius,
                      center_x + radius, center_y + radius],
                    fill=color + (180,))
        # 光晕
        draw.ellipse([center_x - radius - 5, center_y - radius - 5,
                      center_x + radius + 5, center_y + radius + 5],
                    fill=color + (50,))
        # 内部光芒
        draw.ellipse([center_x - radius // 2, center_y - radius // 2,
                      center_x + radius // 2, center_y + radius // 2],
                    fill=(255, 255, 200, 200))
    
    else:
        # 默认球体
        draw.ellipse([center_x - radius, center_y - radius,
                      center_x + radius, center_y + radius],
                    fill=color + (255,), outline=(color[0] // 2, color[1] // 2, color[2] // 2, 255))
        # 光泽
        draw.ellipse([center_x - radius // 2, center_y - radius // 2,
                      center_x - radius // 4, center_y - radius // 4],
                    fill=(255, 255, 255, 150))


def draw_cauldron(draw: ImageDraw.ImageDraw, width: int, height: int,
                  heat_level: float = 0.0) -> None:
    """绘制坩埚"""
    center_x = width // 2
    center_y = height // 2
    
    # 火焰（根据火候）
    if heat_level > 0:
        flame_intensity = int(heat_level * 2.55)
        flame_color = (255, max(50, 255 - flame_intensity), 0)
        
        # 主火焰
        draw.polygon([
            (center_x - 40, center_y + 60),
            (center_x, center_y + 20),
            (center_x + 40, center_y + 60)
        ], fill=flame_color + (200,))
        
        # 内焰
        draw.polygon([
            (center_x - 20, center_y + 60),
            (center_x, center_y + 35),
            (center_x + 20, center_y + 60)
        ], fill=(255, 255, 150, 200))
    
    # 坩埚底座
    draw.ellipse([center_x - 70, center_y + 50, center_x + 70, center_y + 70],
                 fill=(80, 80, 80, 255), outline=(50, 50, 50, 255))
    
    # 坩埚主体
    draw.ellipse([center_x - 80, center_y - 40, center_x + 80, center_y + 60],
                 fill=(60, 60, 80, 255), outline=(40, 40, 60, 255))
    
    # 坩埚内部（根据火候显示液体）
    liquid_color = (100, 100, 150, 200)
    if heat_level > 30:
        r = min(255, 100 + int(heat_level * 1.5))
        g = max(0, 150 - int(heat_level))
        b = max(0, 200 - int(heat_level))
        liquid_color = (r, g, b, 200)
    
    draw.ellipse([center_x - 65, center_y - 20, center_x + 65, center_y + 40],
                 fill=liquid_color)
    
    # 坩埚边缘高光
    draw.ellipse([center_x - 80, center_y - 40, center_x + 80, center_y - 10],
                 fill=(100, 100, 130, 100), outline=None)
    
    # 把手
    # 左把手
    draw.ellipse([center_x - 95, center_y - 10, center_x - 75, center_y + 30],
                 fill=(70, 70, 90, 255), outline=(50, 50, 70, 255))
    # 右把手
    draw.ellipse([center_x + 75, center_y - 10, center_x + 95, center_y + 30],
                 fill=(70, 70, 90, 255), outline=(50, 50, 70, 255))


def draw_customer(draw: ImageDraw.ImageDraw, width: int, height: int,
                  skin_color: Tuple[int, int, int] = (255, 220, 200),
                  hair_color: Tuple[int, int, int] = (100, 70, 30),
                  clothing_color: Tuple[int, int, int] = (100, 100, 200),
                  mood: str = "neutral") -> None:
    """绘制顾客头像"""
    center_x = width // 2
    center_y = height // 2
    
    # 衣服
    draw.ellipse([center_x - 40, center_y + 10, center_x + 40, center_y + 45],
                 fill=clothing_color + (255,), outline=(clothing_color[0] // 2, clothing_color[1] // 2, clothing_color[2] // 2, 255))
    
    # 头部
    draw.ellipse([center_x - 30, center_y - 35, center_x + 30, center_y + 15],
                 fill=skin_color + (255,), outline=(skin_color[0] - 30, skin_color[1] - 30, skin_color[2] - 30, 255))
    
    # 头发
    draw.ellipse([center_x - 35, center_y - 45, center_x + 35, center_y - 15],
                 fill=hair_color + (255,), outline=(hair_color[0] // 2, hair_color[1] // 2, hair_color[2] // 2, 255))
    
    # 眼睛
    eye_y = center_y - 10
    # 左眼
    draw.ellipse([center_x - 18, eye_y - 5, center_x - 8, eye_y + 5],
                 fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    # 右眼
    draw.ellipse([center_x + 8, eye_y - 5, center_x + 18, eye_y + 5],
                 fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    
    # 瞳孔
    if mood == "angry":
        # 愤怒时瞳孔变小
        pupil_size = 2
    else:
        pupil_size = 3
    
    draw.ellipse([center_x - 14, eye_y - 2, center_x - 10, eye_y + 2],
                 fill=(30, 30, 60, 255))
    draw.ellipse([center_x + 10, eye_y - 2, center_x + 14, eye_y + 2],
                 fill=(30, 30, 60, 255))
    
    # 嘴巴（根据心情）
    mouth_y = center_y + 5
    if mood == "happy":
        # 微笑
        draw.arc([center_x - 12, mouth_y - 5, center_x + 12, mouth_y + 10],
                0, 180, fill=(0, 0, 0, 255), width=2)
    elif mood == "angry":
        # 生气
        draw.arc([center_x - 12, mouth_y + 5, center_x + 12, mouth_y + 20],
                180, 360, fill=(0, 0, 0, 255), width=2)
        # 眉毛
        draw.line([center_x - 22, eye_y - 12, center_x - 10, eye_y - 8],
                  fill=(0, 0, 0, 255), width=2)
        draw.line([center_x + 22, eye_y - 12, center_x + 10, eye_y - 8],
                  fill=(0, 0, 0, 255), width=2)
    elif mood == "impatient":
        # 不耐烦
        draw.line([center_x - 10, mouth_y, center_x + 10, mouth_y],
                 fill=(0, 0, 0, 255), width=2)
    else:
        # 中性
        draw.line([center_x - 8, mouth_y + 2, center_x + 8, mouth_y + 2],
                 fill=(0, 0, 0, 255), width=2)


def draw_button(draw: ImageDraw.ImageDraw, width: int, height: int,
                text: str = "",
                bg_color: Tuple[int, int, int] = (128, 128, 128),
                text_color: Tuple[int, int, int] = (0, 0, 0),
                border_radius: int = 10) -> None:
    """绘制按钮"""
    # 按钮背景
    draw.rounded_rectangle([0, 0, width - 1, height - 1],
                           radius=border_radius,
                           fill=bg_color + (255,),
                           outline=(0, 0, 0, 255),
                           width=2)
    
    # 高光效果
    draw.rounded_rectangle([3, 3, width - 4, height // 2],
                           radius=border_radius - 2,
                           fill=(255, 255, 255, 50))
    
    # 文字
    if text:
        try:
            font = ImageFont.truetype("arial.ttf", min(width, height) // 3)
        except:
            font = ImageFont.load_default()
        
        # 计算文字位置
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        text_x = (width - text_width) // 2
        text_y = (height - text_height) // 2
        
        draw.text((text_x, text_y), text, fill=text_color + (255,), font=font)


def draw_workshop_background(width: int, height: int) -> Image.Image:
    """绘制工坊背景"""
    img = Image.new('RGB', (width, height), (210, 180, 140))
    draw = ImageDraw.Draw(img)
    
    # 木质墙壁纹理
    for i in range(0, height, 30):
        shade = 20 if i // 30 % 2 == 0 else 0
        draw.rectangle([0, i, width, i + 29],
                      fill=(210 - shade, 180 - shade, 140 - shade))
        draw.line([0, i + 29, width, i + 29],
                 fill=(180, 150, 110), width=1)
    
    # 地板
    floor_y = height - 100
    draw.rectangle([0, floor_y, width, height],
                   fill=(139, 115, 85))
    
    # 地板线条
    for i in range(0, width, 50):
        draw.line([i, floor_y, i, height],
                 fill=(120, 100, 70), width=1)
    
    # 窗户
    window_x = width // 2 - 100
    window_y = 50
    window_w = 200
    window_h = 150
    
    # 窗框
    draw.rectangle([window_x - 10, window_y - 10, window_x + window_w + 10, window_y + window_h + 10],
                  fill=(101, 67, 33), outline=(60, 40, 20), width=3)
    
    # 窗户玻璃
    draw.rectangle([window_x, window_y, window_x + window_w, window_y + window_h],
                  fill=(135, 206, 235, 200))
    
    # 窗户分割
    draw.line([window_x + window_w // 2, window_y, window_x + window_w // 2, window_y + window_h],
             fill=(101, 67, 33), width=5)
    draw.line([window_x, window_y + window_h // 2, window_x + window_w, window_y + window_h // 2],
             fill=(101, 67, 33), width=5)
    
    # 装饰：墙上的架子
    shelf_x = 50
    shelf_y = 300
    draw.rectangle([shelf_x, shelf_y, shelf_x + 150, shelf_y + 10],
                  fill=(139, 69, 19), outline=(100, 50, 15), width=2)
    
    # 右边的架子
    shelf_x2 = width - 200
    draw.rectangle([shelf_x2, shelf_y, shelf_x2 + 150, shelf_y + 10],
                  fill=(139, 69, 19), outline=(100, 50, 15), width=2)
    
    return img


def generate_all_assets():
    """生成所有素材"""
    print("Generating game assets...")
    
    # 1. 工坊背景
    print("Generating workshop background...")
    bg = draw_workshop_background(1200, 800)
    bg.save(os.path.join(ASSETS_DIR, "workshop_background.png"))
    
    # 2. 坩埚
    print("Generating cauldron images...")
    for heat in [0, 25, 50, 75, 100]:
        img = create_transparent_image(200, 200)
        draw = ImageDraw.Draw(img)
        draw_cauldron(draw, 200, 200, heat)
        img.save(os.path.join(ASSETS_DIR, f"cauldron_heat_{heat}.png"))
    
    # 3. 药水瓶（为每种药水生成）
    print("Generating potion bottles...")
    
    potions = [
        ("healing", RED, "Heal"),
        ("greater_healing", (220, 20, 60), "G.Heal"),
        ("super_healing", (255, 50, 50), "S.Heal"),
        ("strength", ORANGE, "Str"),
        ("greater_strength", (255, 140, 0), "G.Str"),
        ("speed", CYAN, "Spd"),
        ("greater_speed", (0, 191, 255), "G.Spd"),
        ("haste", (0, 255, 255), "Haste"),
        ("invisibility", PURPLE, "Invis"),
        ("greater_invisibility", VIOLET, "G.Inv"),
        ("fire_resistance", BLUE, "F.Res"),
        ("greater_fire_resistance", (30, 144, 255), "G.FR"),
        ("mana", (65, 105, 225), "Mana"),
        ("greater_mana", (100, 149, 237), "G.Mana"),
        ("super_mana", (138, 43, 226), "S.Mana"),
        ("water_breathing", TEAL, "W.Br"),
        ("greater_water_breathing", (0, 128, 128), "G.WB"),
        ("night_vision", GREEN, "N.V"),
        ("greater_night_vision", (34, 139, 34), "G.NV"),
        ("luck", GOLD, "Luck"),
        ("minor_luck", (255, 223, 0), "M.Luck"),
        ("confusion", PINK, "Conf"),
        ("venom", BROWN, "Venom"),
        ("fire_bottle", YELLOW, "Fire")
    ]
    
    for name, color, label in potions:
        img = create_transparent_image(64, 96)
        draw = ImageDraw.Draw(img)
        draw_potion_bottle(draw, 64, 96, color, label)
        img.save(os.path.join(ASSETS_DIR, f"potion_{name}.png"))
    
    # 4. 材料图标
    print("Generating material icons...")
    
    materials = [
        ("red_herb", RED, "herb"),
        ("blue_mushroom", BLUE, "mushroom"),
        ("crystal", WHITE, "crystal"),
        ("moonflower", PURPLE, "flower"),
        ("dragon_scale", ORANGE, "scale"),
        ("fairy_dust", PINK, "dust"),
        ("goblin_ear", GREEN, "herb"),
        ("unicorn_hair", WHITE, "hair"),
        ("black_pearl", BROWN, "pearl"),
        ("fire_essence", YELLOW, "essence")
    ]
    
    for name, color, mat_type in materials:
        img = create_transparent_image(64, 64)
        draw = ImageDraw.Draw(img)
        draw_material_ball(draw, 64, 64, color, mat_type)
        img.save(os.path.join(ASSETS_DIR, f"material_{name}.png"))
    
    # 5. 顾客头像
    print("Generating customer avatars...")
    
    skin_colors = [
        (255, 220, 200),  # 浅色
        (240, 200, 170),  # 中等
        (200, 160, 130),  # 较深
        (170, 120, 90),   # 深色
    ]
    
    hair_colors = [
        (50, 30, 10),     # 深棕
        (100, 70, 30),    # 棕色
        (255, 200, 100),  # 金色
        (0, 0, 0),        # 黑色
        (180, 50, 50),    # 红色
    ]
    
    clothing_colors = [
        (100, 100, 200),  # 蓝色
        (200, 100, 100),  # 红色
        (100, 200, 100),  # 绿色
        (150, 100, 200),  # 紫色
        (200, 150, 100),  # 橙色
    ]
    
    moods = ["happy", "neutral", "impatient", "angry"]
    
    for i in range(8):  # 生成8个变体
        skin = skin_colors[i % len(skin_colors)]
        hair = hair_colors[i % len(hair_colors)]
        clothing = clothing_colors[i % len(clothing_colors)]
        
        for mood in moods:
            img = create_transparent_image(80, 100)
            draw = ImageDraw.Draw(img)
            draw_customer(draw, 80, 100, skin, hair, clothing, mood)
            img.save(os.path.join(ASSETS_DIR, f"customer_{i}_{mood}.png"))
    
    # 6. 按钮
    print("Generating button templates...")
    
    button_types = [
        ("normal", GRAY),
        ("gold", GOLD),
        ("red", RED),
        ("green", GREEN),
        ("blue", BLUE),
    ]
    
    for name, color in button_types:
        img = create_transparent_image(150, 50)
        draw = ImageDraw.Draw(img)
        draw_button(draw, 150, 50, "", color, BLACK)
        img.save(os.path.join(ASSETS_DIR, f"button_{name}.png"))
    
    # 7. 空槽位
    print("Generating slot images...")
    for size in [50, 60, 80]:
        img = create_transparent_image(size, size)
        draw = ImageDraw.Draw(img)
        draw.rectangle([2, 2, size - 3, size - 3],
                      fill=(200, 200, 200, 100),
                      outline=DARK_GRAY + (255,),
                      width=2)
        img.save(os.path.join(ASSETS_DIR, f"slot_{size}.png"))
    
    print(f"\nAll assets generated in: {ASSETS_DIR}")
    print("\nGenerated files:")
    
    # 列出生成的文件
    for file in os.listdir(ASSETS_DIR):
        print(f"  - {file}")
    
    print(f"\nTotal: {len(os.listdir(ASSETS_DIR))} files")


if __name__ == "__main__":
    generate_all_assets()
