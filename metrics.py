import mujoco
import mujoco.viewer
import numpy as np
import matplotlib.pyplot as plt


class Metrics:
    def __init__(self):
        self.base_pos = []
        self.base_yaw = []
        self.torque_effort = []
        self.foot_xyz = []

    def record_data(self, data, model, ctrl):
        # Траектория
        self.base_pos.append(data.qpos[0:3].copy())

        # Движение правой ноги задней
        foot_site = "foot_hind_right"
        sid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_SITE, foot_site.encode())
        self.foot_xyz.append(data.site_xpos[sid].copy())

        # Моменты движков
        self.torque_effort.append(np.sum(np.abs(ctrl)))

        # Повороты робо-собаки
        quat = data.qpos[3:7]
        yaw = np.arctan2(
            2 * (quat[0] * quat[3] + quat[1] * quat[2]),
            1 - 2 * (quat[2] ** 2 + quat[3] ** 2)
        )
        self.base_yaw.append(yaw)

    def plot_results(self):
        base_pos = np.array(self.base_pos)
        foot_xyz = np.array(self.foot_xyz)
        base_yaw = np.unwrap(np.array(self.base_yaw))
        torque_effort = np.array(self.torque_effort)
        distance = np.sum(np.linalg.norm(np.diff(base_pos[:, :2], axis=0), axis=1))
        print(f"Пройденное расстояние: {distance:.3f} м")

        fig, axes = plt.subplots(2, 2, figsize=(12, 8))

        axes[0, 0].plot(base_pos[:, 0], base_pos[:, 1])
        axes[0, 0].set_xlabel('Позиция X (м)')
        axes[0, 0].set_ylabel('Позиция Y (м)')
        axes[0, 0].set_title('Траектория')
        axes[0, 0].grid(True)
        axes[0, 0].axis('equal')

        axes[0, 1].plot(foot_xyz[:, 0], foot_xyz[:, 2])
        axes[0, 1].set_xlabel('Позиция X (м)')
        axes[0, 1].set_ylabel('Высота поднятия (м)')
        axes[0, 1].set_title('Движение правой ноги задней')
        axes[0, 1].grid(True)

        axes[1, 0].plot(base_yaw)
        axes[1, 0].set_xlabel('Шаг симуляции')
        axes[1, 0].set_ylabel('Угол поворота (рад)')
        axes[1, 0].set_title('Повороты робо-собаки')
        axes[1, 0].grid(True)

        axes[1, 1].plot(torque_effort)
        axes[1, 1].set_xlabel('Шаг симуляции')
        axes[1, 1].set_ylabel('Суммарный момент (Н·м)')
        axes[1, 1].set_title('Моменты движков')
        axes[1, 1].grid(True)
        plt.tight_layout()
        plt.show()