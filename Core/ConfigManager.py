import json
import os

class ConfigManager:
    def __init__(self):
        self.configs = {}
        self.config_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Config')
    
    def load_config(self, config_name):
        """加载指定名称的配置文件"""
        config_path = os.path.join(self.config_dir, f'{config_name}.json')
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                self.configs[config_name] = json.load(f)
            return self.configs[config_name]
        else:
            print(f"配置文件 {config_name}.json 不存在")
            return {}
    
    def get_config(self, config_name, key=None, default=None):
        """获取配置值"""
        if config_name not in self.configs:
            self.load_config(config_name)
        
        if key is None:
            return self.configs.get(config_name, default)
        else:
            return self.configs.get(config_name, {}).get(key, default)
    
    def set_config(self, config_name, key, value):
        """设置配置值"""
        if config_name not in self.configs:
            self.load_config(config_name)
        
        if config_name not in self.configs:
            self.configs[config_name] = {}
        
        self.configs[config_name][key] = value
    
    def save_config(self, config_name):
        """保存配置到文件"""
        if config_name in self.configs:
            config_path = os.path.join(self.config_dir, f'{config_name}.json')
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(self.configs[config_name], f, ensure_ascii=False, indent=2)
            return True
        return False
