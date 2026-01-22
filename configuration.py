import os


def check_files(scene):
    if not os.path.exists(scene):
        print(f"Ошибка: файл сцены '{scene}' не найден!")
        return False
    return True


class Configuration:
    def __init__(self, robots: list, scenes: list):
        self.robots = robots
        self.scenes = scenes

    def select_scene(self):
        print("Доступные сцены:")
        for i, scene in enumerate(self.scenes, 1):
            print(f"  {i}. {scene}")

        while True:
            try:
                choice = int(input(f"Выберите сцену (1-{len(self.scenes)}): "))
                if 1 <= choice <= len(self.scenes):
                    selected_scene = self.scenes[choice - 1]
                    print(f"Выбрана сцена: {selected_scene}")
                    return selected_scene
                else:
                    print(f"Пожалуйста, введите число от 1 до {len(self.scenes)}")
            except ValueError:
                print("Пожалуйста, введите число!")

    def select_robot(self):
        print("Доступные роботы:")
        for i, robot in enumerate(self.robots, 1):
            print(f"  {i}. {robot}")

        while True:
            try:
                choice = int(input(f"Выберите робота (1-{len(self.robots)}): "))
                if 1 <= choice <= len(self.robots):
                    selected_robot = self.robots[choice - 1]
                    print(f"Выбран робот: {selected_robot}")
                    return choice
                else:
                    print(f"Пожалуйста, введите число от 1 до {len(self.robots)}")
            except ValueError:
                print("Пожалуйста, введите число!")

