import numpy as np
import cv2
import pytesseract

class SpatiotemporalSensor:
    """
    【理论映射】：层级一 - 客观接口与分辨率滤镜 (The Objective Interface Layer)
    对应公理第 1 步与第 2 步。执行时空切片 (\Delta x^{(k)})，剥离 P_2 (视野外盲区)，
    并将高清微观状态强制打包为 P_1 (率失真等价类)。
    """
    def __init__(self, m_size=10, fov_size=300, ocr_engine_path=r'E:\Program Files\Tesseract-OCR\tesseract.exe'):
        # 观测系统的空间分辨率下限 (\Delta x^{(k)})
        self.m = m_size          
        self.fov = fov_size      # 视野绝对边界 (剥离 P_2)
        
        # 挂载高级语言解析器 (跨模态特征提取)
        pytesseract.pytesseract.tesseract_cmd = ocr_engine_path
        
    def _sample_objective_reality(self):
        """
        从客观时空 \Omega_{total} 中截取一个切片。
        (为了架构纯粹性，这里用 pyautogui 截取真实屏幕，代表客观宇宙的采样)
        """
        try:
            import pyautogui
            x, y = pyautogui.position()
            # 划定客观宇宙的观测边界，剔除 P_2 (视野外绝对不可知区域)
            left = int(x - self.fov / 2)
            top = int(y - self.fov / 2)
            screenshot = pyautogui.screenshot(region=(left, top, self.fov, self.fov))
            return np.array(screenshot)
        except Exception as e:
            # 如果客观宇宙连接失败，返回死寂的虚空
            return np.zeros((self.fov, self.fov, 3), dtype=np.uint8)

    def tick_perception(self):
        """
        【时间切片 \Delta t^{(k)}】：在当前时间帧内，完成所有的压缩与特征提取。
        返回给基底的，是剔除了冗余信息的纯粹“能量字典”。
        """
        # 1. 采样客观现实
        raw_pixels = self._sample_objective_reality()
        bottom_up_features = {}
        
        # 2. 高维语义提取 (OCR 商空间映射)
        # 将复杂的像素拓扑，坍缩为离散的高维符号
        gray_img = cv2.cvtColor(raw_pixels, cv2.COLOR_RGB2GRAY)
        try:
            text = pytesseract.image_to_string(gray_img, lang='chi_sim+eng').strip()
            if "危险" in text or "DANGER" in text.upper():
                bottom_up_features["符号_危险警告"] = 250.0
            elif "食物" in text or "FOOD" in text.upper() or "能量" in text:
                bottom_up_features["符号_食物引诱"] = 280.0
        except Exception:
            pass # 语言皮层未响应，沉默
            
        # 3. 强制率失真压缩 (P_1 打包)
        # 将 300x300 的客观细节，无情地碾碎、池化为 10x10 的等价类矩阵 (\sim_D)
        if raw_pixels.shape[0] > 0 and raw_pixels.shape[1] > 0:
            compressed_matrix = cv2.resize(raw_pixels, (self.m, self.m), interpolation=cv2.INTER_AREA)
        else:
            compressed_matrix = np.zeros((self.m, self.m, 3))
            
        # 4. 从 P_1 等价类中提取底层的热力学物理特征 (红光与绿光)
        R = compressed_matrix[:, :, 0].astype(int)
        G = compressed_matrix[:, :, 1].astype(int)
        B = compressed_matrix[:, :, 2].astype(int)
        
        red_energy = np.sum(np.maximum(0, R - G - B))
        green_energy = np.sum(np.maximum(0, G - R - B))
        
        if red_energy > 500:
            bottom_up_features["视觉_高频红光"] = min(200.0, red_energy / 5.0)
        if green_energy > 500:
            bottom_up_features["视觉_平稳绿光"] = min(200.0, green_energy / 5.0)
            
        return bottom_up_features