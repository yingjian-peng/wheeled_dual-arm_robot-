# SailorR1Pro 轮式双臂机器人模型

三个格式目录均可独立复制。URDF 和 MJCF 各自使用同目录下的 `meshes/`，USD 已内嵌网格。

| 用途 | 加载入口 | 说明 |
| --- | --- | --- |
| ROS 2 / RViz | [SailorR1Pro.urdf](SailorR1Pro_urdf/urdf/SailorR1Pro.urdf) | ROS 包名为 `sailorr1pro_description` |
| 运动规划 | [SailorR1Pro_planning.urdf](SailorR1Pro_urdf/urdf/SailorR1Pro_planning.urdf) | 配套使用 [SailorR1Pro_planning.srdf](SailorR1Pro_urdf/urdf/SailorR1Pro_planning.srdf) |
| MuJoCo | [SailorR1Pro.xml](SailorR1Pro_mjcf/mjcf/SailorR1Pro.xml) | 22 个执行器，混合控制，步长 0.002 秒 |
| Isaac Sim | [SailorR1Pro.usd](SailorR1Pro_usd/SailorR1Pro.usd) | 浮动底盘，24 个刚体，22 个可动关节，1 个雷达固定关节 |

## ROS 2 与 RViz

将整个 `SailorR1Pro_urdf` 目录复制到 ROS 2 工作空间的 `src/` 下。加载 ROS 2 环境后，在工作空间根目录运行以下命令。

```bash
colcon build --packages-select sailorr1pro_description --symlink-install --merge-install
source install/setup.bash
ros2 launch sailorr1pro_description display.launch.py
```

启动时可添加 `gui:=false` 关闭关节滑块。`base_footprint` 是导航地面投影坐标系，`car_link` 是底盘坐标系。左右驱动轮的惯量按直径 0.2 米、宽 0.0895 米、质量 0.1 千克的实心圆柱估算。获得实测质量后，按质量比例调整惯量。

[SailorR1Pro.csv](SailorR1Pro_urdf/urdf/SailorR1Pro.csv) 是历史 CAD 导出数据，保留了 `base_link.STL` 等旧网格名，仅供参考。

## MuJoCo

安装 MuJoCo Python 包后，在本说明所在目录运行以下命令。移动模型时需保留 `mjcf/` 与 `meshes/` 的相对位置。

```bash
python3 -m mujoco.viewer --mjcf=SailorR1Pro_mjcf/mjcf/SailorR1Pro.xml
```

## Isaac Sim

直接打开 USD 或将它引用到场景中。默认根节点为 `/Sailor_R1_Pro`，关节系统根节点为 `/Sailor_R1_Pro/car_link`，单位为米，Z 轴向上。

USD 由主 URDF 转换，保留质量、惯量、关节轴、角度限位和驱动力矩上限。底盘采用盒形碰撞体，其他刚体采用凸包。末端、相机和 `base_footprint` 保留为坐标系，未配置相机或雷达传感器。

运行仿真前需添加物理场景和地面，并按控制方式设置驱动增益与速度限制。已用 OpenUSD 检查文件依赖、网格拓扑和关节轴，尚未在 Isaac Sim 中验证动力学。
