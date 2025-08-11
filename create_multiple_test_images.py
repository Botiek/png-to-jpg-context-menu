#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Создает несколько тестовых PNG изображений для проверки множественной конвертации
"""

from PIL import Image, ImageDraw

def create_test_images():
    """Создает несколько тестовых изображений"""
    images = [
        ("test1.png", (200, 150), (255, 0, 0), "RED"),
        ("test2.png", (300, 200), (0, 255, 0), "GREEN"),
        ("test3.png", (250, 180), (0, 0, 255), "BLUE"),
        ("test4.png", (180, 120), (255, 255, 0), "YELLOW")
    ]
    
    for filename, size, color, label in images:
        # Создаем изображение
        img = Image.new('RGB', size, color)
        draw = ImageDraw.Draw(img)
        
        # Добавляем текст
        try:
            from PIL import ImageFont
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            font = ImageFont.load_default()
        
        # Центрируем текст
        text_bbox = draw.textbbox((0, 0), label, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        text_x = (size[0] - text_width) // 2
        text_y = (size[1] - text_height) // 2
        
        # Рисуем текст с обводкой
        draw.text((text_x, text_y), label, fill=(255, 255, 255), font=font)
        
        # Сохраняем как PNG
        img.save(filename, "PNG")
        print(f"✅ Создан: {filename} ({size[0]}x{size[1]} пикселей)")
    
    print(f"\n🎉 Создано {len(images)} тестовых изображений!")

if __name__ == "__main__":
    create_test_images()
