import open3d as o3d
from randomObject import DummyDepthEnv  # 假设你有一个类似的环境

# 假设你知道相机的内参
# 对于一个 640x480 的图像，一个合理的猜测可能是：
width, height = 640, 480
fx, fy = 525.0, 525.0  # 焦距
cx, cy = width / 2, height / 2  # 主点
intrinsics = o3d.camera.PinholeCameraIntrinsic(width, height, fx, fy, cx, cy)

# 使用上面定义的 DummyDepthEnv
env = DummyDepthEnv()
depth_obs = env.reset()

# --- Open3D 可视化 ---
vis = o3d.visualization.Visualizer()
vis.create_window()

# 第一次创建点云
depth_o3d = o3d.geometry.Image(depth_obs)
pcd = o3d.geometry.PointCloud.create_from_depth_image(depth_o3d, intrinsics)
pcd.transform(
    [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]]
)  # 翻转坐标系以方便查看

# 将点云添加到可视化器
vis.add_geometry(pcd)

print("按 'q' 键关闭 Open3D 窗口以退出...")

keep_running = True
while keep_running:
    action = env.action_space.sample()
    depth_obs, _, done, _ = env.step(action)

    # 创建新的点云
    new_depth_o3d = o3d.geometry.Image(depth_obs)
    new_pcd = o3d.geometry.PointCloud.create_from_depth_image(new_depth_o3d, intrinsics)
    new_pcd.transform([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]])

    # 用新的点更新旧的点云
    pcd.points = new_pcd.points
    pcd.colors = new_pcd.colors  # 如果有颜色信息

    # 更新渲染
    vis.update_geometry(pcd)
    keep_running = vis.poll_events()
    vis.update_renderer()

    if done:
        env.reset()

vis.destroy_window()
