from .AIAPIClient import AIAPIClient

class AIPlayer:
    def __init__(self, player_id, name, ai_client, event_manager, logger):
        self.player_id = player_id
        self.name = name
        self.ai_client = ai_client
        self.event_manager = event_manager
        self.logger = logger
        self.strategy = None
        self.units = []
        self.resources = 0
        self.vision_range = 10
        
        # 注册事件
        self.event_manager.subscribe('ENTITY_CREATED', self.on_entity_created)
        self.event_manager.subscribe('ENTITY_DEATH', self.on_entity_death)
    
    def set_strategy(self, strategy):
        """设置AI策略"""
        self.strategy = strategy
        self.strategy.set_ai_player(self)
    
    def set_resources(self, resources):
        """设置资源数量"""
        self.resources = resources
    
    def add_resource(self, amount):
        """增加资源"""
        self.resources += amount
    
    def spend_resource(self, amount):
        """消耗资源"""
        if self.resources >= amount:
            self.resources -= amount
            return True
        return False
    
    def add_unit(self, unit):
        """添加单位"""
        self.units.append(unit)
    
    def remove_unit(self, unit):
        """移除单位"""
        if unit in self.units:
            self.units.remove(unit)
    
    def get_units(self):
        """获取所有单位"""
        return self.units.copy()
    
    def get_unit_count(self):
        """获取单位数量"""
        return len(self.units)
    
    def make_decision(self, game_state):
        """做出决策"""
        if self.strategy:
            return self.strategy.make_decision(game_state)
        return None
    
    def execute_decision(self, decision):
        """执行决策"""
        if self.strategy:
            self.strategy.execute_decision(decision)
    
    def update(self, delta_time):
        """更新AI玩家"""
        if self.strategy:
            self.strategy.update(delta_time)
    
    def on_entity_created(self, entity):
        """实体创建时调用"""
        # 检查是否是自己的单位
        if hasattr(entity, 'player_id') and entity.player_id == self.player_id:
            self.add_unit(entity)
    
    def on_entity_death(self, entity):
        """实体死亡时调用"""
        # 检查是否是自己的单位
        if hasattr(entity, 'player_id') and entity.player_id == self.player_id:
            self.remove_unit(entity)
    
    def get_vision(self):
        """获取视野范围"""
        return self.vision_range
    
    def set_vision(self, vision_range):
        """设置视野范围"""
        self.vision_range = vision_range
