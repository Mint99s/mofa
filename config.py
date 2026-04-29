# 游戏配置文件

# 屏幕尺寸
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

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
DARK_GREEN = (0, 100, 0)
GOLD = (255, 215, 0)
MAROON = (128, 0, 0)
TEAL = (0, 128, 128)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
LIME = (0, 255, 0)
INDIGO = (75, 0, 130)
VIOLET = (148, 0, 211)
DARK_BROWN = (101, 67, 33)
LIGHT_BROWN = (205, 133, 63)
SKY_BLUE = (135, 206, 235)
DARK_GRAY = (64, 64, 64)

# 工作坊背景颜色
WORKSHOP_BG = (210, 180, 140)  # 木质颜色
FLOOR_COLOR = (139, 115, 85)

# 游戏参数
INITIAL_GOLD = 100
INITIAL_SATISFACTION = 100
MIN_SATISFACTION = 0
MAX_SATISFACTION = 100

# 坩埚参数
INITIAL_HEAT = 0
MAX_HEAT = 100
MIN_HEAT = 0
HEAT_INCREMENT = 5
HEAT_DECREMENT = 2

# 搅拌参数
INITIAL_STIR_COUNT = 0
STIR_INCREMENT = 1

# 每日参数
CUSTOMERS_PER_DAY = 5
DAY_DURATION = 180  # 秒

# 升级费用
CRUCIBLE_UPGRADE_COST = [50, 100, 200, 400]
HEAT_UPGRADE_COST = [30, 80, 150, 300]
STIR_UPGRADE_COST = [20, 50, 100, 200]

# 最大等级
MAX_CRUCIBLE_LEVEL = 4
MAX_HEAT_LEVEL = 4
MAX_STIR_LEVEL = 4

# 材料槽位
INITIAL_MATERIAL_SLOTS = 3
UPGRADED_MATERIAL_SLOTS = 5

# 订单时间（秒）
ORDER_TIME_LIMIT = 120

# 满意度变化
SATISFACTION_SUCCESS = 10
SATISFACTION_FAIL = -15
SATISFACTION_WRONG_POTION = -5

# 金币奖励乘数
GOLD_MULTIPLIER = 1.0

# 初始库存
INITIAL_INVENTORY = {
    "red_herb": 10,
    "blue_mushroom": 10,
    "crystal": 10,
    "moonflower": 5,
    "dragon_scale": 2,
    "fairy_dust": 3,
    "goblin_ear": 5,
    "unicorn_hair": 1,
    "black_pearl": 2,
    "fire_essence": 3
}

# 材料价格
MATERIAL_PRICES = {
    "red_herb": 5,
    "blue_mushroom": 8,
    "crystal": 12,
    "moonflower": 15,
    "dragon_scale": 25,
    "fairy_dust": 20,
    "goblin_ear": 10,
    "unicorn_hair": 50,
    "black_pearl": 30,
    "fire_essence": 18
}
