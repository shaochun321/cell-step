import hashlib

class StructureX:
    """基本结构 X：虚拟电路节点 (0.0 到 1.0)"""
    def __init__(self, name):
        self.name = name
        self.value = 0.0  

    def activate(self, amount=0.2):
        self.value = min(1.0, self.value + amount)
        
    def fade(self):
        self.value = 0.0 

class StructureY:
    """基本结构 Y：节点之间的纽带 (0.0 到 1.0)"""
    def __init__(self, node1, node2, initial_val=0.0):
        self.nodes = {node1, node2}
        self.value = initial_val

    def strengthen(self, amount=0.2):
        self.value = min(1.0, self.value + amount)
        
    def fade(self):
        self.value = 0.0 

class TopologicalStage:
    """虚拟拓扑舞台 (The Stage)"""
    def __init__(self):
        self.nodes = {}  
        self.edges = {}  
        self.script_library = {} # 永久保留的剧本符号 (长期记忆)

    def add_node(self, name):
        if name not in self.nodes:
            self.nodes[name] = StructureX(name)

    def get_edge(self, n1, n2):
        key = tuple(sorted([str(n1), str(n2)]))
        if key not in self.edges:
            self.edges[key] = StructureY(key[0], key[1])
        return self.edges[key]

    def input_signal(self, active_nodes):
        for name in active_nodes:
            self.add_node(name)
            self.nodes[name].activate(amount=1.0) 

    def step_evolution(self):
        active_names = [n for n, x in self.nodes.items() if x.value >= 0.8]
        for i in range(len(active_names)):
            for j in range(i + 1, len(active_names)):
                edge = self.get_edge(active_names[i], active_names[j])
                edge.strengthen(amount=0.5) 

    def extract_symbol(self):
        """当拓扑达到极值 (Y=1.0)，使用确定性哈希进行状态压缩"""
        stable_edges = []
        for key, edge in self.edges.items():
            if edge.value >= 1.0:
                stable_edges.append(f"{key[0]}-{key[1]}")
                
        if len(stable_edges) >= 1: 
            # 【核心修复 1】：排序！保证 A-B 和 B-A 生成的结构描述完全一致
            stable_edges.sort()
            structure_desc = f"拓扑桥接: [{', '.join(stable_edges)}]"
            
            # 【核心修复 2】：遍历记忆库，如果曾经见过这个拓扑剧本，直接返回！(触发既视感)
            for existing_sym, desc in self.script_library.items():
                if desc == structure_desc:
                    return existing_sym
                    
            # 【核心修复 3】：如果是全新剧本，不再用随机数，而是用哈希算法生成唯一ID
            hash_id = hashlib.md5(structure_desc.encode('utf-8')).hexdigest()[:4]
            new_symbol = f"SYM_STRUCT_{hash_id}"
            
            self.script_library[new_symbol] = structure_desc
            print(f"   ✨ [舞台压缩] 发现全新拓扑结构！已固化为永久索引 k：【{new_symbol}】")
            return new_symbol
            
        return None

    def reset_stage(self):
        for node in self.nodes.values(): node.fade()
        for edge in self.edges.values(): edge.fade()