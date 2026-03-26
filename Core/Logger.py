import datetime
import os

class Logger:
    def __init__(self, log_level='INFO'):
        self.log_levels = {
            'DEBUG': 0,
            'INFO': 1,
            'WARNING': 2,
            'ERROR': 3,
            'CRITICAL': 4
        }
        self.current_level = self.log_levels.get(log_level, 1)
        self.log_file = None
        self.log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Logs')
        os.makedirs(self.log_dir, exist_ok=True)
    
    def set_level(self, log_level):
        """设置日志级别"""
        if log_level in self.log_levels:
            self.current_level = self.log_levels[log_level]
    
    def set_log_file(self, filename):
        """设置日志文件"""
        self.log_file = os.path.join(self.log_dir, filename)
    
    def _log(self, level, message):
        """内部日志记录方法"""
        if self.log_levels[level] >= self.current_level:
            timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            log_message = f"[{timestamp}] [{level}] {message}"
            
            # 输出到控制台
            print(log_message)
            
            # 写入日志文件
            if self.log_file:
                with open(self.log_file, 'a', encoding='utf-8') as f:
                    f.write(log_message + '\n')
    
    def debug(self, message):
        """记录DEBUG级别日志"""
        self._log('DEBUG', message)
    
    def info(self, message):
        """记录INFO级别日志"""
        self._log('INFO', message)
    
    def warning(self, message):
        """记录WARNING级别日志"""
        self._log('WARNING', message)
    
    def error(self, message):
        """记录ERROR级别日志"""
        self._log('ERROR', message)
    
    def critical(self, message):
        """记录CRITICAL级别日志"""
        self._log('CRITICAL', message)
