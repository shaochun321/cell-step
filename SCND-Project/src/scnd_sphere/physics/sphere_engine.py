import numpy as np
import matplotlib.pyplot as plt
from copy import deepcopy

class VestibularSphere:
    """
    SCND-Vestibular 物理球体引擎 V1.0 (纯物理载体)
    基于纯 NumPy 张量运算，支持惯性、离心力、欧拉力与内部黏弹性解算。
    """
    def __init__(self, radius=0.1, num_cells=1000, connection_radius=0.025):
        self.R = radius               # 刚性外壳半径 (米)
        self.N = num_cells            # 内部细胞数量
        self.r_conn = connection_radius # 物理拓扑连接的临界距离
        
        print(f"[创世引擎] 正在半径 {self.R}m 的球壳内生成 {self.N} 个细胞...")
        
        # 1. 核心运动学张量 (N x 3)
        self.positions = self._generate_uniform_points()
        self.velocities = np.zeros((self.N, 3))
        
        # 2. 构建初始物理拓扑 (细胞间的弹簧网)
        self.adjacency_matrix, self.rest_lengths = self._build_topology()
        edges = np.sum(self.adjacency_matrix) / 2
        print(f"[创世引擎] 拓扑编织完成！共建立 {int(edges)} 根内部物理弹簧。\n")

    def _generate_uniform_points(self):
        """使用舍选法在三维球体内均匀生成初始坐标。"""
        points = []
        while len(points) < self.N:
            pt = np.random.uniform(-self.R, self.R, 3)
            if np.linalg.norm(pt) <= self.R:
                points.append(pt)
        return np.array(points)

    def _build_topology(self):
        """计算初始距离矩阵，确立哪些细胞互为物理邻居。"""
        diff = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=-1)
        
        adjacency = (distances < self.r_conn) & (distances > 0)
        rest_lengths = distances * adjacency 
        return adjacency, rest_lengths

    def _compute_internal_forces(self):
        """计算内部弹簧的挤压/拉伸力 (胡克定律)。"""
        diff = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=-1)
        
        epsilon = 1e-8 # 防止除以零
        directions = diff / (distances[..., np.newaxis] + epsilon)
        
        k_spring = 50.0  # 细胞群的弹性刚度
        displacement = distances - self.rest_lengths
        spring_force_scalar = -k_spring * displacement * self.adjacency_matrix
        
        # 将标量力乘以方向并求和，得到每个细胞的受力向量
        internal_forces = np.sum(spring_force_scalar[..., np.newaxis] * directions, axis=1)
        return internal_forces

    def step_physics(self, linear_accel=[0.,0.,0.], angular_vel=[0.,0.,0.], angular_accel=[0.,0.,0.], dt=0.01):
        """
        终极时间推演引擎：在非惯性系下解算运动微分方程。
        """
        # 1. 平移惯性力: -a
        inertial_forces = -np.array(linear_accel)
        
        w = np.array(angular_vel)
        alpha = np.array(angular_accel)
        
        # 2. 欧拉力: -alpha x r (角加速瞬间的撕裂力)
        euler_forces = -np.cross(alpha, self.positions)
        
        # 3. 离心力: -w x (w x r) (旋转产生的向外抛离力)
        centrifugal_forces = -np.cross(w, np.cross(w, self.positions))
        
        # 4. 内部弹簧力与黏性阻尼力 (-c * v)
        spring_forces = self._compute_internal_forces()
        damping_forces = -5.0 * self.velocities
        
        # 5. 合成总加速度 (假设细胞质量 m=1)
        total_accelerations = (inertial_forces + euler_forces + centrifugal_forces 
                               + spring_forces + damping_forces)
        
        # 6. 欧拉积分更新时空状态
        self.velocities += total_accelerations * dt
        self.positions += self.velocities * dt
        
        # 7. 刚性外壳的绝对碰撞约束
        dists_from_center = np.linalg.norm(self.positions, axis=-1)
        outside_indices = dists_from_center > self.R
        if np.any(outside_indices):
            self.positions[outside_indices] = (self.positions[outside_indices] / 
                                              dists_from_center[outside_indices][:, np.newaxis]) * self.R
            self.velocities[outside_indices] *= 0.1 # 撞墙动能损耗


# ==========================================
# 独立测试模块：极端离心力试炼
# ==========================================
if __name__ == "__main__":
    # 实例化物理引擎
    brain_sphere = VestibularSphere(radius=0.1, num_cells=1000, connection_radius=0.025)
    initial_positions = deepcopy(brain_sphere.positions)
    
    # 施加持续的 Z 轴高速旋转 (离心力)
    print("\n[物理测试] 警告：系统正在承受 Z 轴极限角速度 (30.0 rad/s)...")
    w_vector = [0.0, 0.0, 30.0] 
    
    for step in range(80): # 模拟 80 帧
        brain_sphere.step_physics(angular_vel=w_vector, dt=0.01)

    print("[物理测试] 物理结算完成！正在渲染全息图景...")

    # 可视化对比
    fig = plt.figure(figsize=(12, 6))
    
    # 图 1：创世初始状态 (均匀分布)
    ax1 = fig.add_subplot(121, projection='3d')
    ax1.scatter(initial_positions[:,0], initial_positions[:,1], initial_positions[:,2], 
                c='gray', s=10, alpha=0.5)
    ax1.set_title("Initial State (Tabula Rasa)")
    ax1.set_xlim([-0.1, 0.1]); ax1.set_ylim([-0.1, 0.1]); ax1.set_zlim([-0.1, 0.1])
    
    # 图 2：离心力爆发后的拓扑变形状态 (中心出现空洞)
    ax2 = fig.add_subplot(122, projection='3d')
    dist_from_Z_axis = np.sqrt(brain_sphere.positions[:,0]**2 + brain_sphere.positions[:,1]**2)
    ax2.scatter(brain_sphere.positions[:,0], brain_sphere.positions[:,1], brain_sphere.positions[:,2], 
                c=dist_from_Z_axis, cmap='cool', s=15, edgecolors='k', linewidths=0.2)
    ax2.set_title("Deformed State (Centrifugal Topology)")
    ax2.set_xlim([-0.1, 0.1]); ax2.set_ylim([-0.1, 0.1]); ax2.set_zlim([-0.1, 0.1])
    
    plt.show()