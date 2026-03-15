import numpy as np

class ConcentricShells:
    """
    SCND 神经模态的几何基底。
    在空间中生成多个半径递增的、完美均匀的同心球面点云。
    """
    def __init__(self, radii=[0.03, 0.06, 0.09], points_per_shell=[200, 500, 800]):
        """
        radii: 同心球面的半径列表
        points_per_shell: 每一层球面上分布的神经元数量 (外层面积大，神经元应更多)
        """
        assert len(radii) == len(points_per_shell), "半径层数必须与节点分布层数一致"
        
        self.radii = radii
        self.points_per_shell = points_per_shell
        self.num_layers = len(radii)
        
        # 存储所有层的节点坐标
        # self.shell_nodes[i] 就是第 i 层球面上所有神经元的三维坐标 (N_i, 3)
        self.shell_nodes = []
        
        self._build_concentric_geometry()

    def _build_concentric_geometry(self):
        """生成完美的同心球面矩阵"""
        print(f"[几何构造] 正在生成 {self.num_layers} 层同心神经感受球面...")
        for i in range(self.num_layers):
            r = self.radii[i]
            n_points = self.points_per_shell[i]
            
            # 使用黄金螺旋算法生成绝对均匀的球面点阵
            nodes = self._fibonacci_sphere(samples=n_points, radius=r)
            self.shell_nodes.append(nodes)
            
            print(f"  -> 第 {i} 层 | 半径: {r:.3f}m | 神经节点数: {n_points}")

    def _fibonacci_sphere(self, samples=1000, radius=1.0):
        """
        核心数学：斐波那契球面点云生成算法。
        保证球面上每一个感受器控制的局部面积（感受野）绝对相等。
        """
        # 黄金角公式：pi * (3 - sqrt(5))
        phi = np.pi * (3. - np.sqrt(5.))  
        
        # 使用 numpy 矢量化计算
        i = np.arange(samples)
        # y 坐标从 1 到 -1 均匀分布
        y = 1 - (i / float(samples - 1)) * 2 
        # r_xz 是在对应的 y 高度上，x-z 平面切圆的半径
        r_xz = np.sqrt(1 - y * y) 
        
        theta = phi * i
        
        x = np.cos(theta) * r_xz
        z = np.sin(theta) * r_xz
        
        # 合并坐标并乘以半径
        points = np.stack([x, y, z], axis=1) * radius
        return points

# ==========================================
# 独立测试模块：观赏完美的几何图景
# ==========================================
if __name__ == "__main__":
    import matplotlib.pyplot as plt
    
    # 构建 3 层同心球面，分别有 200, 500, 800 个神经元
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    
    # 渲染全息几何
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # 不同的层使用不同的颜色和透明度
    colors = ['#ff4757', '#2ed573', '#1e90ff']
    alphas = [1.0, 0.6, 0.3]
    sizes = [20, 10, 5]
    
    for i in range(shells.num_layers):
        nodes = shells.shell_nodes[i]
        ax.scatter(nodes[:,0], nodes[:,1], nodes[:,2], 
                   c=colors[i], alpha=alphas[i], s=sizes[i], 
                   label=f"Layer {i} (r={shells.radii[i]})", edgecolors='none')
        
    ax.set_title("SCND Concentric Neural Shells\n(Fibonacci Lattice)", fontsize=14)
    ax.set_box_aspect([1, 1, 1])
    ax.axis('off') # 关闭坐标轴，纯享几何美感
    ax.legend()
    plt.show()