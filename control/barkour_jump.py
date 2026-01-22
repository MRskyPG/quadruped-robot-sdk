import numpy as np


class BarkourJump:
    def __init__(self):
        self.paused = False

    def key_callback(self, keycode):
        if chr(keycode) == ' ':
            self.paused = not self.paused

    def controller(self, model, data, q_ref, t):
        # количество приводов
        n = model.nu
        torques = [0., 0., 0., 0., 0., 0., 0., 0., 0., 0., 0., 0.]
        for i in range(n):
            if (i + 1) % 3 == 0:
                torques[i] = 1 * np.sin(5 * t + 5)

        return torques