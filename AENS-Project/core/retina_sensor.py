import numpy as np
import cv2
import mss
import pyautogui

class RetinaSensor:
    """
    物理视网膜传感器 (进化版：仿生焦点视野)
    不再截取全屏，而是只截取【当前鼠标(眼球焦点)】周围特定大小的视野框。
    """
    def __init__(self, m_size=10, fov_size=300):
        self.m = m_size
        self.fov = fov_size  # Field of View (视野大小)：默认 300x300 像素
        self.sct = mss.mss()
        
        # 获取物理屏幕的边界限制
        self.screen_w, self.screen_h = pyautogui.size()

    def capture_photons(self):
        """截取焦点区域的像素，并降维压缩"""
        # 1. 神经反馈：获取当前眼球(鼠标)的真实物理坐标
        gaze_x, gaze_y = pyautogui.position()
        
        # 2. 计算仿生焦点框 (Focal Bounding Box)
        # 保证视野框不会超出屏幕物理边界
        top = max(0, gaze_y - self.fov // 2)
        left = max(0, gaze_x - self.fov // 2)
        
        # 防止右侧和下侧越界
        width = self.fov
        height = self.fov
        if left + width > self.screen_w:
            width = self.screen_w - left
        if top + height > self.screen_h:
            height = self.screen_h - top

        # 定义截屏区域
        monitor_zone = {"top": top, "left": left, "width": width, "height": height}
        
        # 3. 仅截取焦点内的光波
        sct_img = self.sct.grab(monitor_zone)
        img_bgra = np.array(sct_img)
        img_rgb = cv2.cvtColor(img_bgra, cv2.COLOR_BGRA2RGB)
        
        # 4. 将这 300x300 的精细画面，转化为积体电路认识的 10x10 光敏矩阵
        if width > 0 and height > 0:
            retina_matrix = cv2.resize(img_rgb, (self.m, self.m), interpolation=cv2.INTER_AREA)
        else:
            retina_matrix = np.zeros((self.m, self.m, 3))
            
        # 💡【进化：视神经分化】
        # 同时返回 10x10 的物理能量矩阵，和 300x300 的高清语义画面（留给 OCR 读取）
        return retina_matrix, img_rgb