#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Тестовый скрипт для проверки работы PNG в JPG конвертера
"""

import os
import sys
from PIL import Image

def create_test_png():
    """Создает тестовый PNG файл для проверки"""
    # Создаем простое изображение
    img = Image.new('RGBA', (100, 100), (255, 0, 0, 128))  # Полупрозрачный красный
    
    # Добавляем текст
    from PIL import ImageDraw, ImageFont
    draw = ImageDraw.Draw(img)
    
    # Пытаемся использовать стандартный шрифт
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 40), "TEST", fill=(255, 255, 255, 255), font=font)
    
    # Сохраняем как PNG
    test_file = "test_image.png"
    img.save(test_file, "PNG")
    print(f"Создан тестовый файл: {test_file}")
    return test_file

def test_conversion():
    """Тестирует конвертацию PNG в JPG"""
    from png_to_jpg_converter import convert_png_to_jpg
    
    # Создаем тестовый файл
    test_file = create_test_png()
    
    if not os.path.exists(test_file):
        print("Ошибка: Не удалось создать тестовый файл")
        return
    
    # Конвертируем
    output_file = "test_image.jpg"
    print(f"Тестируем конвертацию {test_file} -> {output_file}")
    
    success = convert_png_to_jpg(test_file, output_file)
    
    if success and os.path.exists(output_file):
        print("✓ Конвертация успешна!")
        
        # Показываем информацию о файлах
        png_size = os.path.getsize(test_file)
        jpg_size = os.path.getsize(output_file)
        
        print(f"PNG размер: {png_size} байт")
        print(f"JPG размер: {jpg_size} байт")
        print(f"Сжатие: {((png_size - jpg_size) / png_size * 100):.1f}%")
        
        # Удаляем тестовые файлы
        os.remove(test_file)
        os.remove(output_file)
        print("Тестовые файлы удалены")
    else:
        print("✗ Конвертация не удалась")
        if os.path.exists(test_file):
            os.remove(test_file)

if __name__ == "__main__":
    print("Тестирование PNG в JPG конвертера")
    print("=" * 40)
    
    try:
        test_conversion()
    except Exception as e:
        print(f"Ошибка при тестировании: {e}")
    
    print("\nНажмите Enter для выхода...")
    input()
