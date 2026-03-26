from Core import ConfigManager, EventManager, Logger, GameLoop
from Entity import EntityManager
from AI import AIAPIClient, AIPlayer, APIBasedStrategy

class WarriorSimulation:
    def __init__(self):
        # 初始化核心模块
        self.config_manager = ConfigManager()
        self.event_manager = EventManager()
        self.logger = Logger()
        self.game_loop = GameLoop(self.config_manager, self.event_manager, self.logger)
        
        # 初始化实体管理器
        self.entity_manager = EntityManager(self.event_manager, self.logger)
        
        # 初始化AI相关
        self.ai_players = []
        self._initialize_ai()
        
        self.logger.info("Warrior Simulation 初始化完成")
    
    def _initialize_ai(self):
        """初始化AI玩家"""
        ai_config = self.config_manager.get_config('ai')
        if not ai_config:
            self.logger.error("无法加载AI配置")
            return
        
        # 创建AI API客户端
        api_config = ai_config.get('api_config', {})
        ai_client = AIAPIClient(
            api_key=api_config.get('api_key', ''),
            base_url=api_config.get('base_url', ''),
            model_name=api_config.get('model_name', '')
        )
        
        # 创建AI玩家
        for player_config in ai_config.get('players', []):
            ai_player = AIPlayer(
                player_id=player_config.get('id', 0),
                name=player_config.get('name', 'AI玩家'),
                ai_client=ai_client,
                event_manager=self.event_manager,
                logger=self.logger
            )
            
            # 设置资源
            initial_resources = self.config_manager.get_config('game', 'initial_resources', 1000)
            ai_player.set_resources(initial_resources)
            
            # 设置策略
            strategy_type = player_config.get('strategy', 'api_based')
            if strategy_type == 'api_based':
                strategy = APIBasedStrategy()
                ai_player.set_strategy(strategy)
            
            self.ai_players.append(ai_player)
            self.logger.info(f"创建AI玩家: {ai_player.name} (ID: {ai_player.player_id})")
    
    def start(self):
        """启动游戏"""
        self.logger.info("Warrior Simulation 开始")
        self.event_manager.publish('GAME_START')
    
    def stop(self):
        """停止游戏"""
        self.logger.info("Warrior Simulation 停止")
        self.event_manager.publish('GAME_STOP')

if __name__ == "__main__":
    try:
        # 创建游戏实例
        game = WarriorSimulation()
        
        # 启动游戏
        game.start()
    except KeyboardInterrupt:
        print("\n游戏被用户中断")
    except Exception as e:
        print(f"游戏运行出错: {e}")
        import traceback
        traceback.print_exc()
