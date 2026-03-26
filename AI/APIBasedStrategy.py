from .AIStrategy import AIStrategy

class APIBasedStrategy(AIStrategy):
    def __init__(self):
        super().__init__()
        self.decision_cooldown = 2.0  # 决策冷却时间（秒）
        self.time_since_last_decision = 0
    
    def update(self, delta_time):
        """更新策略"""
        self.time_since_last_decision += delta_time
    
    def make_decision(self, game_state):
        """使用AI API生成决策"""
        if self.time_since_last_decision < self.decision_cooldown:
            return None
        
        self.time_since_last_decision = 0
        
        try:
            # 生成提示词
            prompt = self.generate_prompt(game_state)
            
            # 调用AI API
            ai_response = self.ai_player.ai_client.generate_response(prompt)
            
            if not ai_response:
                self.logger.warning("AI API返回空响应")
                return None
            
            # 解析AI响应
            decision = self.parse_ai_response(ai_response)
            
            return decision
        except Exception as e:
            self.logger.error(f"生成决策时出错: {e}")
            return None
    
    def execute_decision(self, decision):
        """执行决策"""
        if not decision:
            return
        
        try:
            # 根据决策类型执行不同的操作
            if decision["type"] == "move":
                self.execute_move(decision)
            elif decision["type"] == "attack":
                self.execute_attack(decision)
            elif decision["type"] == "recruit":
                self.execute_recruit(decision)
            elif decision["type"] == "defend":
                self.execute_defend(decision)
        except Exception as e:
            self.logger.error(f"执行决策时出错: {e}")
    
    def generate_prompt(self, game_state):
        """生成AI提示词"""
        # 构建游戏状态描述
        state_description = self._build_state_description(game_state)
        
        # 构建提示词
        prompt = f"""你是一位古代战争指挥官，现在正在指挥一场战斗。以下是当前的游戏状态：

{state_description}

请你根据当前局势，做出最佳决策。你的决策应该以JSON格式输出，包含以下字段：
- type: 决策类型，可以是move（移动）、attack（攻击）、recruit（招募）或defend（防御）
- units: 参与决策的单位ID列表
- target: 目标位置或目标单位ID（根据决策类型而定）
- reason: 做出该决策的理由

例如：
{{
  "type": "move",
  "units": [1, 2, 3],
  "target": [10, 15],
  "reason": "将部队移动到有利位置，准备攻击敌人"
}}

请确保你的决策是合理的，并且符合战争策略。"""
        
        return prompt
    
    def _build_state_description(self, game_state):
        """构建游戏状态描述"""
        description = []
        
        # 添加资源信息
        description.append(f"你的资源：{self.ai_player.resources}")
        
        # 添加己方单位信息
        friendly_units = self.ai_player.get_units()
        description.append(f"你的单位数量：{len(friendly_units)}")
        for unit in friendly_units:
            attr_comp = unit.get_component("AttributeComponent")
            if attr_comp:
                description.append(f"- 单位ID {unit.entity_id}: {unit.entity_type}，生命值 {attr_comp.current_health}/{attr_comp.max_health}，位置 {unit.position}")
        
        # 添加敌方单位信息（视野内）
        enemy_units = game_state.get("enemy_units", [])
        description.append(f"视野内敌方单位数量：{len(enemy_units)}")
        for unit in enemy_units:
            attr_comp = unit.get_component("AttributeComponent")
            if attr_comp:
                description.append(f"- 敌方单位ID {unit.entity_id}: {unit.entity_type}，生命值 {attr_comp.current_health}/{attr_comp.max_health}，位置 {unit.position}")
        
        # 添加地图信息
        map_info = game_state.get("map_info", {})
        description.append(f"地图大小：{map_info.get('width', 0)}x{map_info.get('height', 0)}")
        
        return "\n".join(description)
    
    def parse_ai_response(self, response):
        """解析AI响应"""
        import json
        
        try:
            # 提取JSON部分
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
            else:
                json_str = response.strip()
            
            # 解析JSON
            decision = json.loads(json_str)
            return decision
        except json.JSONDecodeError as e:
            self.logger.error(f"解析AI响应JSON时出错: {e}")
            self.logger.error(f"AI响应: {response}")
            return None
    
    def execute_move(self, decision):
        """执行移动决策"""
        units = decision.get("units", [])
        target = decision.get("target", [0, 0])
        
        # 发布移动事件
        self.event_manager.publish('MOVE_UNITS', units, target)
    
    def execute_attack(self, decision):
        """执行攻击决策"""
        units = decision.get("units", [])
        target = decision.get("target", 0)
        
        # 发布攻击事件
        self.event_manager.publish('ATTACK_TARGET', units, target)
    
    def execute_recruit(self, decision):
        """执行招募决策"""
        unit_type = decision.get("unit_type", "")
        count = decision.get("count", 1)
        
        # 发布招募事件
        self.event_manager.publish('RECRUIT_UNITS', unit_type, count)
    
    def execute_defend(self, decision):
        """执行防御决策"""
        units = decision.get("units", [])
        position = decision.get("position", [0, 0])
        
        # 发布防御事件
        self.event_manager.publish('DEFEND_POSITION', units, position)
