import numpy as np

class ViscoelasticVolume:
    """
    SCND 物理实体层 (Bulk Layer)
    模拟填充在刚性球壳内部的黏弹性连续/离散介质（质点-弹簧网络）。
    它只管物理形变，对神经系统一无所知。
    """
    def __init__(self, radius=0.1, num_particles=1000, connection_radius=0.025, 
                 k_spring=500.0, c_damping=5.0):
        self.R = radius
        self.N = num_particles
        self.r_conn = connection_radius
        self.k_spring = k_spring     # 弹簧刚度 (越大越不容易被压成饼)
        self.c_damping = c_damping   # 黏性阻尼
        
        # 1. 初始化质点坐标与动力学状态
        self.positions = self._generate_uniform_points()
        self.velocities = np.zeros((self.N, 3))
        
        # 2. 建立内部物理拓扑矩阵
        self.adjacency, self.rest_lengths = self._build_topology()

    def _generate_uniform_points(self):
        """在球体内生成均匀分布的质点"""
        points = []
        while len(points) < self.N:
            pt = np.random.uniform(-self.R, self.R, 3)
            if np.linalg.norm(pt) <= self.R:
                points.append(pt)
        return np.array(points)

    def _build_topology(self):
        """计算初始距离，建立物理弹簧网"""
        diff = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=-1)
        adjacency = (distances < self.r_conn) & (distances > 0)
        rest_lengths = distances * adjacency 
        return adjacency, rest_lengths

    def _compute_internal_forces(self):
        """计算内部介质的挤压与拉伸张量"""
        diff = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=-1)
        
        epsilon = 1e-8
        directions = diff / (distances[..., np.newaxis] + epsilon)
        
        displacement = distances - self.rest_lengths
        spring_force_scalar = -self.k_spring * displacement * self.adjacency
        
        internal_forces = np.sum(spring_force_scalar[..., np.newaxis] * directions, axis=1)
        return internal_forces

    def step(self, dt, specific_force_body, omega_body, alpha_body):
        """
        核心物理步进引擎：
        接收来自 frames.py 转换后的机体坐标系绝对动力学参数。
        """
        # 1. 惯性比力 (已经包含了加速度和重力的等效力)
        # f_body = a_body - g_body，方向与惯性力相反，所以取负号
        inertial_forces = -np.array(specific_force_body)
        
        # 2. 旋转非惯性力
        w = np.array(omega_body)
        alpha = np.array(alpha_body)
        
        euler_forces = -np.cross(alpha, self.positions)
        centrifugal_forces = -np.cross(w, np.cross(w, self.positions))
        
        # 3. 介质内力
        spring_forces = self._compute_internal_forces()
        damping_forces = -self.c_damping * self.velocities
        
        # 4. 动力学结算 (假设 m=1)
        total_accelerations = (inertial_forces + euler_forces + centrifugal_forces 
                               + spring_forces + damping_forces)
        
        # 5. 时间积分更新
        self.velocities += total_accelerations * dt
        self.positions += self.velocities * dt
        
        # 6. 刚性球壳边界碰撞约束
        dists_from_center = np.linalg.norm(self.positions, axis=-1)
        outside = dists_from_center > self.R
        if np.any(outside):
            self.positions[outside] = (self.positions[outside] / 
                                       dists_from_center[outside][:, np.newaxis]) * self.R
            self.velocities[outside] *= 0.1 

    def get_displacement_field(self):
        """
        【极其重要的接口】：向外暴露物理场的形变！
        返回每个质点目前的物理受挫程度 (相对于静息状态的局部压缩/拉伸总量)。
        这正是投影层 (Projection Layer) 需要读取的数据。
        """
        diff = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=-1)
        
        # 计算局部应变幅度总和
        strain = np.sum(np.abs(distances - self.rest_lengths) * self.adjacency, axis=1)
        return strain