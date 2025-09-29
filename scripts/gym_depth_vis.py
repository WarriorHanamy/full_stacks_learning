import cv2
import gymnasium as gym
import numpy as np


# 假设你有一个能生成深度图的 Gym 环境
# 这里我们创建一个虚拟环境来模拟这个过程
class DummyDepthEnv(gym.Env):
    def __init__(self):
        self.observation_space = gym.spaces.Box(
            low=0, high=1, shape=(480, 640), dtype=np.float32
        )
        self.action_space = gym.spaces.Discrete(2)
        self.height, self.width = 480, 640

    def step(self, action):
        # 模拟生成一个动态变化的深度图
        depth_map = np.random.rand(self.height, self.width).astype(np.float32)
        # 模拟一个移动的近处物体
        x, y = np.random.randint(100, 300), np.random.randint(100, 500)
        depth_map[x : x + 80, y : y + 80] *= 0.1

        return depth_map, 0, False, {}

    def reset(self):
        return np.random.rand(self.height, self.width).astype(np.float32)

    def render(self, mode="human"):
        pass  # 我们用自己的方式渲染


# --- 主程序 ---
env = DummyDepthEnv()
depth_obs = env.reset()

print("按 'q' 键退出...")

while True:
    # 1. 从环境中获取深度图
    action = env.action_space.sample()
    depth_obs, _, done, _ = env.step(action)  # depth_obs 是一个 (H, W) 的 NumPy 数组

    # 2. 将深度图转换为可显示的彩色图像
    # 归一化到 0-1
    depth_normalized = cv2.normalize(depth_obs, None, 0, 1, cv2.NORM_MINMAX)
    # 转换为 8-bit 整数 (0-255)
    depth_uint8 = (depth_normalized * 255).astype(np.uint8)
    # 应用伪彩色图
    depth_colormap = cv2.applyColorMap(depth_uint8, cv2.COLORMAP_JET)

    # 3. 显示图像
    cv2.imshow("Streaming Depth Map", depth_colormap)

    # 4. 等待按键，如果按下 'q' 则退出循环
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

    if done:
        env.reset()

# 5. 关闭所有 OpenCV 窗口
cv2.destroyAllWindows()
