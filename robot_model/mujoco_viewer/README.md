# SailorR1Pro 关节预览

在项目根目录运行 `python3 robot_model/mujoco_viewer/view.py`。脚本根据自身位置查找旁边的 SailorR1Pro 模型目录，使用 Python 的 `mujoco` 包和本地图形桌面。

点击右侧 **Control** 标题旁的三角形，拖动滑块设置 22 个关节的角度（弧度）。Joint 面板只读。默认模式会保持姿态，不推进物理仿真。点击 **Clear all** 复位。

如需运行物理仿真，请用 `python3 robot_model/mujoco_viewer/view.py --simulate`，展开 **Control**。两轮控制速度，躯干和头部控制角度，双臂控制力矩。按空格暂停或继续。
