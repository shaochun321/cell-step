"""网络安全数据流拦截器环境"""
import random

class CyberStreamUniverse:
    """真实业务数据流/网络安全日志模拟器"""
    def __init__(self):
        self.stream_cursor = 0
        # 模拟一条混杂了正常业务和 SQL 注入攻击的数据流
        self.raw_logs = [
            {"ip": "192.168.1.5", "action": "LOGIN_SUCCESS", "port": 80},
            {"ip": "10.0.0.12", "action": "QUERY_USER", "port": 443},
            # --- 危险的拓扑结构开始 (攻击前奏) ---
            {"ip": "114.114.114.1", "action": "PORT_SCAN", "port": 22},
            {"ip": "114.114.114.1", "action": "FAILED_LOGIN", "port": 3306},
            {"ip": "114.114.114.1", "action": "SQL_INJECTION_TRY", "port": 80},
            # -----------------------------------
            {"ip": "172.16.0.4", "action": "LOGOUT", "port": 80}
        ]
        
    def stream_next_tick(self):
        """物理世界时间前进一步，吐出一个日志帧"""
        if self.stream_cursor >= len(self.raw_logs):
            return None # 数据流结束
            
        current_log = self.raw_logs[self.stream_cursor]
        self.stream_cursor += 1
        
        # 将结构化的字典打平为“演员列表”，供拓扑舞台提取
        actors = [f"IP_{current_log['ip']}", f"ACT_{current_log['action']}"]
        return actors