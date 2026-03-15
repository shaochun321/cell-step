import time
try:
    import pyautogui
    from PIL import Image
except ImportError:
    print("⚠️ [系统警告] 缺少视觉/运动驱动！请在终端运行: pip install pyautogui pillow")

try:
    import pytesseract
    # 👇 彻底激活底层视觉引擎的绝对路径！
    pytesseract.pytesseract.tesseract_cmd = r'E:\Program Files\Tesseract-OCR\tesseract.exe'
except ImportError:
    print("⚠️ [系统警告] 缺少文字解析引擎！请运行: pip install pytesseract")

class ScreenRetina:
    """真实世界的数字视网膜 (Real-World Screen Retina)"""
    def __init__(self, fovea_size=(400, 300)):
        self.fovea_size = fovea_size
        screen_w, screen_h = pyautogui.size()
        print(f"👁️ [视网膜激活] 成功接入物理显示器！当前分辨率: {screen_w}x{screen_h}")
        print(f"   -> 视觉黄斑中心区大小设定为: {self.fovea_size}")

    def perceive_fovea(self, region=None):
        """截取屏幕区域，将像素世界降维压缩为绝对拓扑符号"""
        try:
            # 1. 视网膜对焦：默认截取屏幕正中央
            if region is None:
                screen_w, screen_h = pyautogui.size()
                x = (screen_w - self.fovea_size[0]) // 2
                y = (screen_h - self.fovea_size[1]) // 2
                region = (x, y, self.fovea_size[0], self.fovea_size[1])

            # 2. 捕捉真实物理光子 (截图)
            screenshot = pyautogui.screenshot(region=region)

            # 3. 尝试进行高维语义提取 (OCR 文本识别)
            try:
                # 尝试提取中英文
                text = pytesseract.image_to_string(screenshot, lang='eng+chi_sim').strip()
                if text:
                    # 剔除乱码，提取前 10 个字符作为拓扑哈希
                    safe_text = "".join(filter(str.isalnum, text))[:10]
                    if safe_text:
                        return f"SYM_SIGHT_TEXT_{safe_text.upper()}"
            except Exception as ocr_e:
                pass # OCR 失败或未配置，静默进入降维退化模式

            # 4. 退化模式：如果没有文字，则提取视野中心的绝对 RGB 颜色作为环境状态
            center_x = self.fovea_size[0] // 2
            center_y = self.fovea_size[1] // 2
            center_pixel = screenshot.getpixel((center_x, center_y))
            
            # 将 RGB 值压缩为哈希符号，例如红色就是 SYM_SIGHT_COLOR_R255G0B0
            color_hash = f"R{center_pixel[0]}G{center_pixel[1]}B{center_pixel[2]}"
            return f"SYM_SIGHT_COLOR_{color_hash}"

        except Exception as e:
            print(f"🌫️ 视觉捕捉失败: {e}")
            return "SYM_SIGHT_BLIND"

class MotorCortex:
    """真实世界的运动皮层 (Real-World Motor Cortex)"""
    def __init__(self):
        print("🦾 [运动皮层激活] 真实键鼠接管协议已生效！")
        print("   -> ⚠️ 【安全协议】: 随时将鼠标甩到屏幕四个角落可强制切断 AI 控制权！(FAILSAFE)")
        pyautogui.FAILSAFE = True

    def execute_action(self, action_sym):
        """将大脑的抽象动作符号转化为物理世界的真实键鼠位移"""
        screen_w, screen_h = pyautogui.size()
        
        if action_sym == "ACT_STAY":
            pass # 发呆，肌肉不收缩
            
        elif action_sym == "ACT_CLICK_CENTER":
            # 真实点击屏幕绝对中心
            pyautogui.click(screen_w // 2, screen_h // 2)
            
        elif action_sym == "ACT_TYPE_A":
            # 真实敲击实体键盘
            pyautogui.press('a')
            
        elif action_sym.startswith("ACT_MOVE_"):
            # 未来可扩展的精准坐标移动 (例如: ACT_MOVE_X100_Y200)
            pass