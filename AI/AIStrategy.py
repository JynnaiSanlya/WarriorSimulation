class AIStrategy:
    def __init__(self):
        self.ai_player = None
        self.event_manager = None
        self.logger = None
    
    def set_ai_player(self, ai_player):
        """设置AI玩家"""
        self.ai_player = ai_player
        self.event_manager = ai_player.event_manager
        self.logger = ai_player.logger
    
    def make_decision(self, game_state):
        """做出决策"""
        raise NotImplementedError("子类必须实现make_decision方法")
    
    def execute_decision(self, decision):
        """执行决策"""
        raise NotImplementedError("子类必须实现execute_decision方法")
    
    def update(self, delta_time):
        """更新策略"""
        pass
    
    def analyze_game_state(self, game_state):
        """分析游戏状态"""
        pass
    
    def generate_prompt(self, game_state):
        """生成AI提示词"""
        pass
    
    def parse_ai_response(self, response):
        """解析AI响应"""
        pass
