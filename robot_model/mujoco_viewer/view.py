#!/usr/bin/env python3
"""在 MuJoCo 原生查看器中调节 SailorR1Pro 关节或运行仿真。"""

import argparse
from pathlib import Path
import time
import xml.etree.ElementTree as ET

import mujoco
import mujoco.viewer


MODEL = (Path(__file__).resolve().parents[1] / "SailorR1Pro"
         / "SailorR1Pro_mjcf" / "mjcf" / "SailorR1Pro.xml")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simulate", action="store_true",
                        help="运行物理仿真，使用 Control 面板控制原有执行器")
    args = parser.parse_args()
    if args.simulate:
        model = mujoco.MjModel.from_xml_path(str(MODEL))
        data = mujoco.MjData(model)
        print("仿真模式：右侧 Control 面板分别控制轮速、躯干和头部角度、双臂力矩。")
        mujoco.viewer.launch(model, data, show_right_ui=True)
        return

    # 被动查看器的 Joint 面板只读。仅在内存中生成角度滑块，
    # 让 Control 的顺序、名称和范围与本模型的单自由度关节一致。
    root = ET.parse(MODEL).getroot()
    for mesh in root.findall("asset/mesh"):
        mesh.set("file", str((MODEL.parent / mesh.attrib["file"]).resolve()))
    actuators = root.find("actuator")
    actuators.clear()
    for joint in root.iterfind("worldbody//joint"):
        name = joint.attrib["name"]
        # 连续轮轴没有机械限位，预览时允许正反各转半圈。
        limits = joint.get("range", "-3.141593 3.141593")
        ET.SubElement(actuators, "position", name=name, joint=name,
                      ctrllimited="true", ctrlrange=limits)
    model = mujoco.MjModel.from_xml_string(ET.tostring(root, encoding="unicode"))
    data = mujoco.MjData(model)
    addresses = model.jnt_qposadr[model.actuator_trnid[:, 0]]
    data.ctrl[:] = data.qpos[addresses]
    print(f"姿态预览：展开右侧 Control 面板，拖动 {model.nu} 个角度滑块（弧度）。")
    print("点击 Control 中的 Clear all 恢复初始姿态。")
    with mujoco.viewer.launch_passive(
        model, data, show_left_ui=False, show_right_ui=True
    ) as viewer:
        with viewer.lock():
            viewer.cam.lookat[:] = (-0.18, 0, 0.87)
            viewer.cam.distance = 2.65
            viewer.cam.azimuth = 145
            viewer.cam.elevation = -12
        while viewer.is_running():
            viewer.sync()
            with viewer.lock():
                data.qpos[addresses] = data.ctrl
                mujoco.mj_forward(model, data)
            time.sleep(1 / 60)


if __name__ == "__main__":
    main()
