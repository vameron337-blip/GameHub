import os
import subprocess


def launch_game(exe_path):
    if not os.path.exists(exe_path):
        return "Ошибка: файл игры не найден."
    subprocess.Popen([exe_path])
    return "Игра запущена."
