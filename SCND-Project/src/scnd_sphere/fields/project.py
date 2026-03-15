import numpy as np

class ProjectionLayer:
    """
    SCND 模块 2.5: 几何投影层 (Geometric Projection Layer)
    负责将体积物理层 (Bulk) 的连续应变场，投影/采样到离散的同心神经球面 (Shells) 上。
    """
    def __init__(self, influence_radius=0.03):
        # 感受野半径 (米)：球面上的神经元能"看"到多远距离内的肉体形变
        # 0.03m 意味着每个神经元只关心它周围 3 厘米内的肉体疼痛
        self.influence_radius = influence_radius

    def project_strain_to_shells(self, shell_nodes_list, bulk_positions, bulk_strain):
        """
        核心投影算法：基于高斯核 (Gaussian Kernel) 的空间采样。
        
        参数:
        - shell_nodes_list: 包含多层球面坐标的列表 [array(N1, 3), array(N2, 3), ...]
        - bulk_positions: 当前物理质点的坐标 array(N_bulk, 3)
        - bulk_strain: 当前物理质点的形变量 array(N_bulk,)
        
        返回:
        - shell_inputs: 包含多层球面神经元接收到的电生理输入的列表
        """
        shell_inputs = []
        
        for i, shell_nodes in enumerate(shell_nodes_list):
            # 1. 计算距离矩阵：这一层所有神经元 (N_s) 到 所有物理质点 (N_b) 的绝对距离
            # shell_nodes 形状: (N_s, 3) -> (N_s, 1, 3)
            # bulk_positions 形状: (N_b, 3) -> (1, N_b, 3)
            # diff 形状: (N_s, N_b, 3)
            diff = shell_nodes[:, np.newaxis, :] - bulk_positions[np.newaxis, :, :]
            distances = np.linalg.norm(diff, axis=-1) # 形状: (N_s, N_b)
            
            # 2. 高斯核平滑权重计算: 距离越近，权重呈指数级上升
            sigma = self.influence_radius
            weights = np.exp(-(distances**2) / (2 * sigma**2))
            
            # 3. 物理截断：切断感受野之外的微弱连接，节省算力并降低噪声
            weights[distances > self.influence_radius] = 0.0
            
            # 4. 权重归一化 (防止质点密集的地方输入过大)
            weight_sums = np.sum(weights, axis=1, keepdims=True)
            # 防止除以零 (如果某个神经元附近刚好没有任何质点，赋予默认权重1.0)
            weight_sums[weight_sums == 0] = 1.0 
            normalized_weights = weights / weight_sums
            
            # 5. 矩阵点乘投影！
            # 将归一化权重 (N_s, N_b) 点乘 物理应变场 (N_b,)
            # 瞬间得到这层球面上所有神经元感受到的等效形变 (N_s,)
            projected_strain = np.dot(normalized_weights, bulk_strain)
            
            shell_inputs.append(projected_strain)
            
        return shell_inputs