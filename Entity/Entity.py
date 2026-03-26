from .Component import Component

class Entity:
    def __init__(self, entity_id, entity_type, x=0, y=0):
        self.entity_id = entity_id
        self.entity_type = entity_type
        self.position = (x, y)
        self.components = {}
        self.active = True
        self.tags = set()
    
    def add_component(self, component_type, component):
        """添加组件"""
        if isinstance(component, Component):
            self.components[component_type] = component
            component.attach(self)
            component.on_attach()
    
    def remove_component(self, component_type):
        """移除组件"""
        if component_type in self.components:
            component = self.components[component_type]
            component.on_detach()
            component.detach()
            del self.components[component_type]
    
    def get_component(self, component_type):
        """获取组件"""
        return self.components.get(component_type)
    
    def has_component(self, component_type):
        """检查是否有指定组件"""
        return component_type in self.components
    
    def update(self, delta_time):
        """更新实体"""
        if self.active:
            for component in self.components.values():
                if component.is_active():
                    component.update(delta_time)
    
    def set_position(self, x, y):
        """设置位置"""
        self.position = (x, y)
    
    def get_position(self):
        """获取位置"""
        return self.position
    
    def set_active(self, active):
        """设置实体是否激活"""
        self.active = active
    
    def is_active(self):
        """检查实体是否激活"""
        return self.active
    
    def add_tag(self, tag):
        """添加标签"""
        self.tags.add(tag)
    
    def remove_tag(self, tag):
        """移除标签"""
        if tag in self.tags:
            self.tags.remove(tag)
    
    def has_tag(self, tag):
        """检查是否有指定标签"""
        return tag in self.tags
    
    def get_tags(self):
        """获取所有标签"""
        return self.tags.copy()
