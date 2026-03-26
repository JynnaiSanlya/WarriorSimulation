from .Entity import Entity

class EntityManager:
    def __init__(self, event_manager, logger):
        self.event_manager = event_manager
        self.logger = logger
        self.entities = {}
        self.entity_id_counter = 0
        self.entities_by_type = {}
        self.entities_by_tag = {}
        
        # 注册事件
        self.event_manager.subscribe('INITIALIZE_MODULES', self.initialize)
        self.event_manager.subscribe('UPDATE', self.update)
        self.event_manager.subscribe('CLEANUP_MODULES', self.cleanup)
    
    def initialize(self):
        """初始化实体管理器"""
        self.logger.info("实体管理器初始化")
    
    def create_entity(self, entity_type, x=0, y=0):
        """创建新实体"""
        entity_id = self.entity_id_counter
        self.entity_id_counter += 1
        
        entity = Entity(entity_id, entity_type, x, y)
        self.entities[entity_id] = entity
        
        # 按类型分组
        if entity_type not in self.entities_by_type:
            self.entities_by_type[entity_type] = []
        self.entities_by_type[entity_type].append(entity)
        
        return entity
    
    def destroy_entity(self, entity_id):
        """销毁实体"""
        if entity_id in self.entities:
            entity = self.entities[entity_id]
            
            # 从类型分组中移除
            if entity.entity_type in self.entities_by_type:
                if entity in self.entities_by_type[entity.entity_type]:
                    self.entities_by_type[entity.entity_type].remove(entity)
                if not self.entities_by_type[entity.entity_type]:
                    del self.entities_by_type[entity.entity_type]
            
            # 从标签分组中移除
            for tag in entity.get_tags():
                if tag in self.entities_by_tag:
                    if entity in self.entities_by_tag[tag]:
                        self.entities_by_tag[tag].remove(entity)
                    if not self.entities_by_tag[tag]:
                        del self.entities_by_tag[tag]
            
            # 销毁实体
            del self.entities[entity_id]
            self.logger.debug(f"实体 {entity_id} 已销毁")
    
    def get_entity(self, entity_id):
        """获取实体"""
        return self.entities.get(entity_id)
    
    def get_entities_by_type(self, entity_type):
        """获取指定类型的所有实体"""
        return self.entities_by_type.get(entity_type, [])
    
    def get_entities_by_tag(self, tag):
        """获取带有指定标签的所有实体"""
        return self.entities_by_tag.get(tag, [])
    
    def get_all_entities(self):
        """获取所有实体"""
        return list(self.entities.values())
    
    def add_tag_to_entity(self, entity_id, tag):
        """为实体添加标签"""
        if entity_id in self.entities:
            entity = self.entities[entity_id]
            entity.add_tag(tag)
            
            # 更新标签分组
            if tag not in self.entities_by_tag:
                self.entities_by_tag[tag] = []
            if entity not in self.entities_by_tag[tag]:
                self.entities_by_tag[tag].append(entity)
    
    def remove_tag_from_entity(self, entity_id, tag):
        """从实体移除标签"""
        if entity_id in self.entities:
            entity = self.entities[entity_id]
            entity.remove_tag(tag)
            
            # 更新标签分组
            if tag in self.entities_by_tag:
                if entity in self.entities_by_tag[tag]:
                    self.entities_by_tag[tag].remove(entity)
                if not self.entities_by_tag[tag]:
                    del self.entities_by_tag[tag]
    
    def update(self, delta_time):
        """更新所有实体"""
        for entity in list(self.entities.values()):
            if entity.is_active():
                entity.update(delta_time)
    
    def cleanup(self):
        """清理实体管理器"""
        self.logger.info("实体管理器清理")
        # 销毁所有实体
        for entity_id in list(self.entities.keys()):
            self.destroy_entity(entity_id)
        
        # 重置计数器
        self.entity_id_counter = 0
    
    def get_entity_count(self):
        """获取实体数量"""
        return len(self.entities)
