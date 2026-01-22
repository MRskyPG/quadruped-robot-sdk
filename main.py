"""
Barkour Robot Simulation

This project uses robot model files from the Barkour VB developed by
Google DeepMind, including the robot XML configuration and STL mesh files.

Source: https://github.com/google-deepmind/mujoco_menagerie/tree/main/google_barkour_vb
Copyright: 2023 DeepMind Technologies Limited
License: Apache License 2.0

All other modules (obstacles in scenes, PD controller, jumping controller, configuration, metrics, this "main" file)
are developed by: Mikhail Rogalsky, Artemiy Shidlovsky, Konstantin Vorontsov. 2026
"""

import mujoco
import mujoco.viewer
import numpy as np
import time
import os
import matplotlib.pyplot as plt
from control.barkour_pd import BarkourPD
from control.barkour_jump import BarkourJump
from metrics import Metrics
import configuration

robots = ["barkour_vb_pd", "barkour_vb_jump"]
scenes_barkour = ["scene_MR.xml", "scene_KV.xml"]


def mujoco_run(model, data, robot, q_ref, metrics):
    with mujoco.viewer.launch_passive(model, data, key_callback=robot.key_callback) as viewer:
        start = time.time()

        while viewer.is_running():
            t = time.time() - start

            if not robot.paused:
                ctrl = robot.controller(model, data, q_ref, t)
                data.ctrl[:] = ctrl  # подача моментов
                mujoco.mj_step(model, data)  # шаг

                metrics.record_data(data, model, ctrl) # собираем данные

            viewer.sync()  # обновление окна


def main():
    # Выбираем робота и сцену
    conf = configuration.Configuration(robots, scenes_barkour)
    robot_num = conf.select_robot()
    scene_file = conf.select_scene()

    if not configuration.check_files(scene_file):
        return

    try:
        if robot_num == 1:
            robot = BarkourPD()
        elif robot_num == 2:
            robot = BarkourJump()

        metrics = Metrics()

        model = mujoco.MjModel.from_xml_path(scene_file)
        data = mujoco.MjData(model)  # состояние симуляции
        key_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_KEY, "home")
        mujoco.mj_resetDataKeyframe(model, data, key_id)
        mujoco.mj_forward(model, data)  # пересчёт кинематики
        q_ref = data.qpos.copy()  # сохраняем эталонную позу

        # цикл
        mujoco_run(model, data, robot, q_ref, metrics)

    except KeyboardInterrupt:
        print("\nСимуляция закончена")

    except Exception as e:
        print(f"\nОшибка в симуляции: {e}")

    finally:
        metrics.plot_results() # рисуем графики


if __name__ == "__main__":
    main()
