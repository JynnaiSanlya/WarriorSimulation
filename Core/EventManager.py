class EventManager:
    def __init__(self):
        self.listeners = {}
    
    def subscribe(self, event_type, listener):
        """订阅事件"""
        if event_type not in self.listeners:
            self.listeners[event_type] = []
        if listener not in self.listeners[event_type]:
            self.listeners[event_type].append(listener)
    
    def unsubscribe(self, event_type, listener):
        """取消订阅事件"""
        if event_type in self.listeners:
            if listener in self.listeners[event_type]:
                self.listeners[event_type].remove(listener)
            if not self.listeners[event_type]:
                del self.listeners[event_type]
    
    def publish(self, event_type, *args, **kwargs):
        """发布事件"""
        if event_type in self.listeners:
            for listener in self.listeners[event_type]:
                try:
                    listener(*args, **kwargs)
                except Exception as e:
                    print(f"处理事件 {event_type} 时出错: {e}")
    
    def clear(self):
        """清空所有事件订阅"""
        self.listeners.clear()
