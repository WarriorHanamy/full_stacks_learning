import gymnasium as gym
import numpy as np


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
