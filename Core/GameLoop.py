import time

class GameLoop:
    def __init__(self, config_manager, event_manager, logger):
        self.config_manager = config_manager
        self.event_manager = event_manager
        self.logger = logger
        self.is_running = False
        self.fps = self.config_manager.get_config('game', 'fps', 60)
        self.frame_time = 1.0 / self.fps
        self.current_time = 0
        self.last_time = 0
        self.delta_time = 0
        
        # 注册事件
        self.event_manager.subscribe('GAME_START', self.start)
        self.event_manager.subscribe('GAME_STOP', self.stop)
    
    def start(self):
        """启动游戏循环"""
        self.logger.info("游戏循环启动")
        self.is_running = True
        self.last_time = time.time()
        
        # 初始化所有模块
        self.event_manager.publish('INITIALIZE_MODULES')
        
        try:
            while self.is_running:
                self.current_time = time.time()
                self.delta_time = self.current_time - self.last_time
                
                if self.delta_time >= self.frame_time:
                    # 更新游戏逻辑
                    self.update(self.delta_time)
                    # 渲染画面
                    self.render()
                    # 处理事件
                    self.handle_events()
                    
                    self.last_time = self.current_time
                else:
                    # 休眠剩余时间，保持稳定帧率
                    time.sleep(self.frame_time - self.delta_time)
        except KeyboardInterrupt:
            self.logger.info("游戏循环被中断")
        finally:
            self.stop()
    
    def stop(self):
        """停止游戏循环"""
        self.logger.info("游戏循环停止")
        self.is_running = False
        self.event_manager.publish('CLEANUP_MODULES')
    
    def update(self, delta_time):
        """更新游戏逻辑"""
        self.event_manager.publish('UPDATE', delta_time)
    
    def render(self):
        """渲染画面"""
        self.event_manager.publish('RENDER')
    
    def handle_events(self):
        """处理事件"""
        self.event_manager.publish('HANDLE_EVENTS')
    
    def get_delta_time(self):
        """获取帧间隔时间"""
        return self.delta_time
    
    def get_current_time(self):
        """获取当前游戏时间"""
        return self.current_time
