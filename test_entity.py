from Core import EventManager, Logger
from Entity import EntityManager, AttributeComponent

# 初始化事件管理器和日志
print("初始化事件管理器和日志...")
event_manager = EventManager()
logger = Logger()

# 测试EntityManager
print("\n测试EntityManager...")
entity_manager = EntityManager(event_manager, logger)

# 创建实体
print("\n创建实体...")
shield_soldier = entity_manager.create_entity('shield_soldier', 10, 10)
print(f"创建盾兵实体: ID={shield_soldier.entity_id}, 类型={shield_soldier.entity_type}, 位置={shield_soldier.position}")

# 添加属性组件
print("\n添加属性组件...")
attr_comp = AttributeComponent(max_health=100, attack=5, defense=15, speed=2, attack_range=1, attack_speed=1.0)
shield_soldier.add_component('AttributeComponent', attr_comp)

# 测试属性组件
print("\n测试属性组件...")
attr = shield_soldier.get_component('AttributeComponent')
if attr:
    print(f"初始生命值: {attr.current_health}/{attr.max_health}")
    print(f"攻击力: {attr.attack}")
    print(f"防御力: {attr.defense}")
    print(f"是否存活: {attr.is_alive_flag()}")
    
    # 测试受到伤害
    damage = attr.take_damage(20)
    print(f"受到20点伤害，实际伤害: {damage}")
    print(f"剩余生命值: {attr.current_health}/{attr.max_health}")
    print(f"是否存活: {attr.is_alive_flag()}")

# 获取实体数量
print(f"\n当前实体数量: {entity_manager.get_entity_count()}")

print("\nEntity模块测试完成！")
