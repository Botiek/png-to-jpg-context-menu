#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Конвертер PNG в JPG для контекстного меню Windows
Конвертирует PNG файлы в JPG без потерь качества
"""

import os
import sys
import time
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image
import threading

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
    
    for file_path in file_paths:
        if not os.path.exists(file_path):
            continue
            
        # Проверяем, что это PNG файл
        if not file_path.lower().endswith('.png'):
            continue
            
        # Создаем путь для JPG файла
        output_path = file_path.rsplit('.', 1)[0] + '.jpg'
        
        # Конвертируем файл
        if convert_png_to_jpg(file_path, output_path):
            success_count += 1
            print(f"✓ Конвертирован: {os.path.basename(file_path)}")
            
            # Удаляем исходный файл если выбрано
            if delete_original:
                try:
                    os.remove(file_path)
                    print(f"  Удален исходный файл: {os.path.basename(file_path)}")
                except Exception as e:
                    print(f"  Ошибка при удалении {file_path}: {e}")
        else:
            error_count += 1
            print(f"✗ Ошибка: {os.path.basename(file_path)}")
    
    return success_count, error_count

def create_gui(file_paths):
    """Создает графический интерфейс для выбора опций"""
    root = tk.Tk()
    root.title("PNG в JPG Конвертер")
    root.geometry("500x300")
    root.resizable(False, False)
    
    # Центрируем окно
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (500 // 2)
    y = (root.winfo_screenheight() // 2) - (300 // 2)
    root.geometry(f"500x300+{x}+{y}")
    
    # Переменные
    delete_original = tk.BooleanVar(value=False)
    
    # Стили
    style = ttk.Style()
    style.theme_use('clam')
    
    # Заголовок
    header_label = tk.Label(root, text="PNG в JPG Конвертер", 
                           font=("Arial", 16, "bold"), fg="#2c3e50")
    header_label.pack(pady=20)
    
    # Информация о файлах
    info_frame = tk.Frame(root)
    info_frame.pack(pady=10, padx=20, fill="x")
    
    tk.Label(info_frame, text=f"Найдено PNG файлов: {len(file_paths)}", 
             font=("Arial", 10)).pack()
    
    # Список файлов (с прокруткой)
    list_frame = tk.Frame(root)
    list_frame.pack(pady=10, padx=20, fill="both", expand=True)
    
    scrollbar = tk.Scrollbar(list_frame)
    scrollbar.pack(side="right", fill="y")
    
    listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, height=6)
    listbox.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=listbox.yview)
    
    for file_path in file_paths:
        listbox.insert(tk.END, os.path.basename(file_path))
    
    # Опции
    options_frame = tk.Frame(root)
    options_frame.pack(pady=15, padx=20, fill="x")
    
    delete_checkbox = tk.Checkbutton(options_frame, text="Удалить исходные PNG файлы после конвертации",
                                    variable=delete_original, font=("Arial", 10))
    delete_checkbox.pack(anchor="w")
    
    # Кнопки
    button_frame = tk.Frame(root)
    button_frame.pack(pady=20, padx=20, fill="x")
    
    def start_conversion():
        """Запускает процесс конвертации"""
        # Отключаем кнопки
        convert_btn.config(state="disabled")
        cancel_btn.config(state="disabled")
        
        # Запускаем конвертацию в отдельном потоке
        def convert_thread():
            success, errors = process_files(file_paths, delete_original.get())
            
            # Показываем результат
            root.after(0, lambda: show_result(success, errors))
        
        threading.Thread(target=convert_thread, daemon=True).start()
    
    def show_result(success, errors):
        """Показывает результат конвертации"""
        message = f"Конвертация завершена!\n\n"
        message += f"Успешно: {success} файлов\n"
        message += f"Ошибок: {errors} файлов\n\n"
        message += "Окно закроется через 3 секунды..."
        
        result_label = tk.Label(root, text=message, font=("Arial", 10), 
                               fg="green" if errors == 0 else "orange")
        result_label.pack(pady=10)
        
        # Закрываем окно через 3 секунды
        root.after(3000, root.destroy)
    
    convert_btn = tk.Button(button_frame, text="Начать конвертацию", 
                           command=start_conversion, bg="#27ae60", fg="white",
                           font=("Arial", 11, "bold"), padx=20, pady=8)
    convert_btn.pack(side="left", padx=(0, 10))
    
    cancel_btn = tk.Button(button_frame, text="Отмена", 
                          command=root.destroy, bg="#e74c3c", fg="white",
                          font=("Arial", 11), padx=20, pady=8)
    cancel_btn.pack(side="left")
    
    # Фокус на кнопку конвертации
    convert_btn.focus_set()
    
    # Привязываем Enter к кнопке конвертации
    root.bind('<Return>', lambda e: start_conversion())
    
    root.mainloop()

def main():
    """Основная функция"""
    # Получаем пути файлов из аргументов командной строки
    if len(sys.argv) < 2:
        print("Использование: python png_to_jpg_converter.py <путь_к_файлу1> [путь_к_файлу2] ...")
        input("Нажмите Enter для выхода...")
        return
    
    file_paths = sys.argv[1:]
    
    # Фильтруем только PNG файлы
    png_files = [f for f in file_paths if f.lower().endswith('.png')]
    
    if not png_files:
        print("PNG файлы не найдены в указанных путях.")
        input("Нажмите Enter для выхода...")
        return
    
    print(f"Найдено {len(png_files)} PNG файлов для конвертации.")
    
    # Создаем GUI
    create_gui(png_files)

if __name__ == "__main__":
    main()
