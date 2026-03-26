from Core import ConfigManager, EventManager, Logger

# 测试ConfigManager
print("测试ConfigManager...")
config_manager = ConfigManager()
game_config = config_manager.get_config('game')
print(f"游戏配置: {game_config}")

# 测试EventManager
print("\n测试EventManager...")
event_manager = EventManager()

# 测试Logger
print("\n测试Logger...")
logger = Logger()
logger.info("这是一条INFO日志")
logger.warning("这是一条WARNING日志")
logger.error("这是一条ERROR日志")

print("\n核心模块测试完成！")
