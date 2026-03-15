import time
from core.cyber_embodiment import ScreenRetina

def run_eye_test():
    print("=== 👁️ 启动 AENS 真实物理视网膜观测仪 ===")
    print("说明：请将不同的窗口（网页、代码、纯色背景）拖到屏幕正中央。")
    print("      按 Ctrl+C 随时终止观测。\n")

    # 挂载视网膜 (默认抓取屏幕中心的 400x300 黄斑视野)
    retina = ScreenRetina()
    
    print("\n⏳ 视神经预热完成，开始持续提取现实世界的降维哈希...\n")
    
    try:
        while True:
            # 凝视物理屏幕中心
            sight_symbol = retina.perceive_fovea()
            
            # 打印视网膜传回给大脑的绝对符号
            print(f"[{time.strftime('%H:%M:%S')}] 🧠 视神经传入拓扑符号: 【{sight_symbol}】")
            
            # 每隔 1.5 秒眨一次眼（防止终端刷屏太快）
            time.sleep(1.5)
            
    except KeyboardInterrupt:
        print("\n\n✅ 观测仪已手动关闭。物理连接切断。")

if __name__ == "__main__":
    run_eye_test()