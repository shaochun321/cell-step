import tkinter as tk
import threading
import time
from core.cyber_embodiment import ScreenRetina, MotorCortex

def run_cyber_sandbox():
    print("=== 🛏️ 启动赛博婴儿床 (打靶沙盒) ===\n")
    
    # 1. 创建一个真实的操作系统窗口！这就是 AI 要面临的真实世界
    root = tk.Tk()
    root.title("AENS 靶场")
    root.geometry("400x300")
    
    # 把窗口强行移到屏幕正中央，方便测试
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry('{}x{}+{}+{}'.format(width, height, x, y))

    def on_button_click():
        btn.config(bg="green", text="被击中了！(Reward +10)")
        print("\n🎯 [物理反馈] 真实世界的按钮被点击了！")

    btn = tk.Button(root, text="目标：点击我！", bg="red", font=("Arial", 14), command=on_button_click)
    btn.pack(expand=True, fill=tk.BOTH, padx=50, pady=50)

    # 2. 启动 AI 的控制线程
    def ai_mind_thread():
        time.sleep(2) # 等待窗口建好
        retina = ScreenRetina()
        motor = MotorCortex()
        
        print("\n👀 1. AI 睁开眼睛：")
        # 让视网膜截取当前屏幕正中央 (也就是我们窗口的位置)
        img, actors = retina.capture_vision(region=(x, y, x+width, y+height))
        print(f"   -> 视网膜传回画面尺寸: {img.size}")
        
        print("\n🧠 2. 假设拓扑大脑下达了动作意图：")
        intent = "ACT_CLICK_CENTER"
        
        print("\n🦾 3. 运动皮层接管，执行物理动作...")
        # 你将亲眼看到你自己的电脑鼠标，像幽灵一样自己滑动到屏幕中心并点击！
        motor.execute_action(intent)
        
        time.sleep(2)
        print("\n✅ 具身操作测试完成！2秒后关闭靶场。")
        root.quit()

    # 将 AI 放在子线程运行，避免阻塞真实窗口的 UI 刷新
    threading.Thread(target=ai_mind_thread, daemon=True).start()
    
    # 启动真实窗口
    root.mainloop()

if __name__ == "__main__":
    run_cyber_sandbox()