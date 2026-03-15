import time

class SimulationClock:
    """
    SCND 宇宙的绝对计时器。
    严格分离：物理仿真时间 (t_sim)、系统墙钟时间 (t_wall) 与数据时间 (t_data)。
    """
    def __init__(self, dt_phys=0.01):
        self.dt = dt_phys           # 物理引擎的固定积分步长 (例如 0.01秒)
        self.t_sim = 0.0            # 仿真宇宙内的绝对时间
        self.step_count = 0         # 积分器走过的总帧数
        
        self.t_wall_start = time.time() # 实验启动时的现实世界时间

    def tick(self):
        """推进一帧物理时间。物理引擎必须且只能调用此方法来前进。"""
        self.t_sim += self.dt
        self.step_count += 1

    def get_sim_time(self):
        return self.t_sim

    def get_wall_time(self):
        """获取现实世界经过的时间，仅用于日志对齐和性能监控。"""
        return time.time() - self.t_wall_start

    def status(self):
        return f"[Clock] 仿真时间: {self.t_sim:.3f}s | 现实耗时: {self.get_wall_time():.3f}s | 帧数: {self.step_count}"