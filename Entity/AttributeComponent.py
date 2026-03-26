from .Component import Component

class AttributeComponent(Component):
    def __init__(self, entity=None, max_health=100, attack=10, defense=5, speed=2, attack_range=1, attack_speed=1.0):
        super().__init__(entity)
        self.max_health = max_health
        self.current_health = max_health
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.attack_range = attack_range
        self.attack_speed = attack_speed
        self.is_alive = True
    
    def update(self, delta_time):
        """更新属性组件"""
        pass
    
    def take_damage(self, damage):
        """受到伤害"""
        if self.is_alive:
            actual_damage = max(0, damage - self.defense)
            self.current_health -= actual_damage
            
            if self.current_health <= 0:
                self.current_health = 0
                self.is_alive = False
                # 发布死亡事件 - 暂时注释，因为Entity类没有event_manager属性
                # if self.entity:
                #     self.entity.event_manager.publish('ENTITY_DEATH', self.entity)
            
            return actual_damage
    
    def heal(self, amount):
        """恢复生命值"""
        if self.is_alive:
            self.current_health = min(self.max_health, self.current_health + amount)
            return amount
        return 0
    
    def is_alive_flag(self):
        """检查是否存活"""
        return self.is_alive
    
    def get_health_percentage(self):
        """获取生命值百分比"""
        return self.current_health / self.max_health
    
    def set_max_health(self, max_health):
        """设置最大生命值"""
        self.max_health = max_health
        self.current_health = min(self.current_health, max_health)
    
    def set_attack(self, attack):
        """设置攻击力"""
        self.attack = attack
    
    def set_defense(self, defense):
        """设置防御力"""
        self.defense = defense
    
    def set_speed(self, speed):
        """设置速度"""
        self.speed = speed
    
    def set_attack_range(self, attack_range):
        """设置攻击距离"""
        self.attack_range = attack_range
    
    def set_attack_speed(self, attack_speed):
        """设置攻击速度"""
        self.attack_speed = attack_speed
