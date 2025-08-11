#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Тестирует графический интерфейс конвертера
"""

import os
import sys
from png_to_jpg_converter import create_gui

def test_gui():
    """Тестирует GUI конвертера"""
    # Проверяем, есть ли тестовый PNG файл
    test_file = "test_image.png"
    if not os.path.exists(test_file):
        print(f"Ошибка: Файл {test_file} не найден")
        print("Сначала создайте тестовое изображение: python create_test_image.py")
        return
    
    print("Запуск графического интерфейса...")
    print("В открывшемся окне:")
    print("1. Выберите опции (удаление исходных файлов)")
    print("2. Нажмите 'Начать конвертацию'")
    print("3. Дождитесь завершения")
    print("4. Окно автоматически закроется через 3 секунды")
    print("\nНажмите Enter для запуска GUI...")
    input()
    
    # Запускаем GUI
    create_gui([test_file])

if __name__ == "__main__":
    test_gui()
