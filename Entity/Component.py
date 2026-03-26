class Component:
    def __init__(self, entity=None):
        self.entity = entity
        self.active = True
    
    def attach(self, entity):
        """将组件附加到实体上"""
        self.entity = entity
    
    def detach(self):
        """将组件从实体上分离"""
        self.entity = None
    
    def update(self, delta_time):
        """更新组件"""
        pass
    
    def on_attach(self):
        """组件附加到实体时调用"""
        pass
    
    def on_detach(self):
        """组件从实体分离时调用"""
        pass
    
    def set_active(self, active):
        """设置组件是否激活"""
        self.active = active
    
    def is_active(self):
        """检查组件是否激活"""
        return self.active
