#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Простой конвертер PNG в JPG для контекстного меню Windows
Работает без GUI, конвертирует файлы и показывает результат в консоли
"""

import os
import sys
import time
from PIL import Image

def convert_png_to_jpg(input_path, output_path, quality=95):
    """Конвертирует PNG файл в JPG с высоким качеством"""
    try:
        with Image.open(input_path) as img:
            # Конвертируем в RGB если изображение в RGBA
            if img.mode in ('RGBA', 'LA', 'P'):
                # Создаем белый фон для прозрачных изображений
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Сохраняем с высоким качеством
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
            return True
    except Exception as e:
        print(f"Ошибка при конвертации {input_path}: {e}")
        return False

def process_files(file_paths, delete_original=False):
    """Обрабатывает список файлов PNG"""
    success_count = 0
    error_count = 0
    
    print(f"Найдено {len(file_paths)} PNG файлов для конвертации...")
    print("=" * 50)
    
    for file_path in file_paths:
        if not os.path.exists(file_path):
            print(f"❌ Файл не найден: {file_path}")
            error_count += 1
            continue
            
        # Проверяем, что это PNG файл
        if not file_path.lower().endswith('.png'):
            print(f"⚠️ Пропущен (не PNG): {file_path}")
            continue
            
        # Создаем путь для JPG файла
        output_path = file_path.rsplit('.', 1)[0] + '.jpg'
        
        print(f"🔄 Конвертирую: {os.path.basename(file_path)}")
        
        # Конвертируем файл
        if convert_png_to_jpg(file_path, output_path):
            success_count += 1
            
            # Показываем размеры файлов
            png_size = os.path.getsize(file_path)
            jpg_size = os.path.getsize(output_path)
            compression = ((png_size - jpg_size) / png_size * 100) if png_size > 0 else 0
            
            print(f"   ✅ Успешно: {os.path.basename(output_path)}")
            print(f"      Размер: {png_size} → {jpg_size} байт ({compression:+.1f}%)")
            
            # Удаляем исходный файл если выбрано
            if delete_original:
                try:
                    os.remove(file_path)
                    print(f"      🗑️ Удален исходный файл")
                except Exception as e:
                    print(f"      ⚠️ Ошибка при удалении: {e}")
        else:
            error_count += 1
            print(f"   ❌ Ошибка конвертации")
    
    return success_count, error_count

def main():
    """Основная функция"""
    print("🖼️ PNG в JPG Конвертер (Простая версия)")
    print("=" * 40)
    
    # Получаем пути файлов из аргументов командной строки
    if len(sys.argv) < 2:
        print("Использование: python png_to_jpg_simple.py <путь_к_файлу1> [путь_к_файлу2] ...")
        print("Или: python png_to_jpg_simple.py --delete <путь_к_файлу1> [путь_к_файлу2] ...")
        input("\nНажмите Enter для выхода...")
        return
    
    # Проверяем флаг удаления исходных файлов
    delete_original = False
    file_paths = sys.argv[1:]
    
    if file_paths[0] == '--delete':
        delete_original = True
        file_paths = file_paths[1:]
        print("🗑️ Режим: исходные PNG файлы будут удалены после конвертации")
    else:
        print("💾 Режим: исходные PNG файлы будут сохранены")
    
    if not file_paths:
        print("❌ Не указаны файлы для конвертации")
        input("\nНажмите Enter для выхода...")
        return
    
    # Фильтруем только PNG файлы
    png_files = [f for f in file_paths if f.lower().endswith('.png')]
    
    if not png_files:
        print("❌ PNG файлы не найдены в указанных путях.")
        input("\nНажмите Enter для выхода...")
        return
    
    print(f"\n📁 Файлы для конвертации:")
    for file in png_files:
        print(f"   • {os.path.basename(file)}")
    
    print(f"\n{'='*50}")
    
    # Конвертируем файлы
    success_count, error_count = process_files(png_files, delete_original)
    
    # Показываем итоговый результат
    print(f"\n{'='*50}")
    print("📊 РЕЗУЛЬТАТ КОНВЕРТАЦИИ:")
    print(f"   ✅ Успешно: {success_count} файлов")
    print(f"   ❌ Ошибок: {error_count} файлов")
    
    if success_count > 0:
        print(f"\n🎉 Конвертация завершена успешно!")
        if delete_original:
            print("🗑️ Исходные PNG файлы удалены")
        else:
            print("💾 Исходные PNG файлы сохранены")
    else:
        print(f"\n❌ Конвертация не удалась")
    
    # Автоматически закрываем окно через 3 секунды
    print(f"\n⏰ Окно закроется через 3 секунды...")
    time.sleep(3)

if __name__ == "__main__":
    main()
