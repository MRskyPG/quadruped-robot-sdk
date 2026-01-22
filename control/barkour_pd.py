import numpy as np


class BarkourPD:
    def __init__(self, kp=80.0, kd=5.0, hip_amp=0.3, knee_amp=1.6, abd_amp=0.4, step_freq=4.0):
        self.KP = kp                # жёсткость PD (позиция)
        self.KD = kd                # демпфирование PD (скорость)
        self.HIP_AMP = hip_amp      # амплитуда шага
        self.KNEE_AMP = knee_amp    # сгиб колена (подъём)
        self.ABD_AMP = abd_amp      # амплитуда поворота
        self.STEP_FREQ = step_freq  # Частота шага

        # Структура ног
        self.LEGS = {
            "fl": {"abd": 0, "hip": 1, "knee": 2, "phase": 0.0, "side": +1},
            "hl": {"abd": 3, "hip": 4, "knee": 5, "phase": np.pi, "side": +1},
            "fr": {"abd": 6, "hip": 7, "knee": 8, "phase": np.pi, "side": -1},
            "hr": {"abd": 9, "hip": 10, "knee": 11, "phase": 0.0, "side": -1},
        }

        # Cостояние управления
        self.paused = False  # Пауза
        self.walk_cmd = 0.0  # Команда движения
        self.turn_cmd = 0.0  # Команда поворота

        self.base_pos = []
        self.base_yaw = []
        self.torque_effort = []
        self.foot_xyz = []

    def key_callback(self, keycode):
        if keycode == 265:  # Стрелка вверх
            self.walk_cmd = 1.0
        elif keycode == 264:  # Стрелка вниз
            self.walk_cmd = -1.0
        elif keycode == 263:  # Стрелка влево
            self.turn_cmd = 1.0
        elif keycode == 262:  # Стрелка вправо
            self.turn_cmd = -1.0
        else:
            try:
                key = chr(keycode).lower()  # перевод keycode в символ
            except:
                return

            if key == 'o':  # стоп
                self.walk_cmd = 0.0
                self.turn_cmd = 0.0
            elif key == 'u':  # ускорение
                self.STEP_FREQ = min(self.STEP_FREQ + 0.2, 3.0)
            elif key == 'j':  # замедление
                self.STEP_FREQ = max(self.STEP_FREQ - 0.2, 0.6)
            elif key == 'p':  # пауза
                self.paused = not self.paused

    # Контроллер
    # Возвращает массив моментов для всех актуаторов
    def controller(self, model, data, q_ref, t):
        torques = np.zeros(model.nu)  # массив моментов
        qpos = data.qpos  # обощённые координаты
        qvel = data.qvel  # обощённые скорости

        for i in range(model.nu):
            joint = model.actuator_trnid[i, 0]  # joint, связанный с actuator
            qid = model.jnt_qposadr[joint]  # получение индекса сустава
            vid = model.jnt_dofadr[joint]  # получение индекса степени свободы
            torques[i] = self.KP * (q_ref[qid] - qpos[qid]) - self.KD * qvel[vid]

        if self.walk_cmd == 0 and self.turn_cmd == 0:  # если нет команды стоять идти и нет команды поворачивать
            return torques
        phase = self.STEP_FREQ * t

        for leg in self.LEGS.values():  # проходим по каждой ноге
            s = np.sin(phase + leg["phase"])  # синус шага для конткретной ноги

            hip = leg["hip"]  # индекс бедра
            joint = model.actuator_trnid[hip, 0]
            qid = model.jnt_qposadr[joint]
            vid = model.jnt_dofadr[joint]
            torques[hip] += self.KP * ((q_ref[qid] - self.walk_cmd * self.HIP_AMP * s) - qpos[qid]) - self.KD * qvel[
                vid]

            knee = leg["knee"]  # индекс колена
            joint = model.actuator_trnid[knee, 0]
            qid = model.jnt_qposadr[joint]
            vid = model.jnt_dofadr[joint]
            torques[knee] += self.KP * ((q_ref[qid] + self.KNEE_AMP * max(0, s)) - qpos[qid]) - self.KD * qvel[vid]

            abd = leg["abd"]  # индекс актуатора (боковое движение ноги)
            joint = model.actuator_trnid[abd, 0]
            qid = model.jnt_qposadr[joint]
            vid = model.jnt_dofadr[joint]
            torques[abd] += self.KP * (
                        (q_ref[qid] + self.turn_cmd * self.ABD_AMP * leg["side"]) - qpos[qid]) - self.KD * qvel[vid]
        return torques
