#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Создает тестовое PNG изображение для проверки конвертера
"""

from PIL import Image, ImageDraw, ImageFont

def create_test_image():
    """Создает красивое тестовое изображение"""
    # Создаем изображение с градиентом
    width, height = 400, 300
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Создаем градиентный фон
    for y in range(height):
        for x in range(width):
            r = int(255 * x / width)
            g = int(255 * y / height)
            b = int(128 + 127 * (x + y) / (width + height))
            draw.point((x, y), fill=(r, g, b, 200))
    
    # Добавляем круг
    circle_center = (200, 150)
    circle_radius = 80
    draw.ellipse([circle_center[0] - circle_radius, circle_center[1] - circle_radius,
                   circle_center[0] + circle_radius, circle_center[1] + circle_radius], 
                  fill=(255, 255, 255, 180), outline=(0, 0, 0, 255), width=3)
    
    # Добавляем текст
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    text = "PNG Test Image"
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    text_x = (width - text_width) // 2
    text_y = (height - text_height) // 2
    
    # Рисуем текст с обводкой
    draw.text((text_x, text_y), text, fill=(255, 255, 255, 255), font=font)
    
    # Сохраняем как PNG
    filename = "test_image.png"
    img.save(filename, "PNG")
    print(f"Создан тестовый файл: {filename}")
    print(f"Размер: {width}x{height} пикселей")
    print(f"Формат: RGBA с прозрачностью")
    
    return filename

if __name__ == "__main__":
    create_test_image()
