# -*- coding: utf-8 -*-
"""
СКРИПТ ДЛЯ ЛОКАЛЬНОГО РАЗВЁРТЫВАНИЯ И ЗАПУСКА ЛАБОРАТОРНЫХ РАБОТ
Автоматическая установка пакетов и запуск Jupyter с открытием браузера

Запуск: python launch_labs.py
"""

import os
import sys
import subprocess
import socket
import webbrowser
import time
import threading
from pathlib import Path

# Цвета для вывода
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*80}{Colors.RESET}")
    print(f"{Colors.BOLD}{text}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*80}{Colors.RESET}\n")

def print_success(text):
    print(f"{Colors.GREEN}✅ {text}{Colors.RESET}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.RESET}")

def print_error(text):
    print(f"{Colors.RED}❌ {text}{Colors.RESET}")

def check_python_version():
    """Проверка версии Python"""
    print_header("ПРОВЕРКА ВЕРСИИ PYTHON")
    
    version = sys.version_info
    print(f"Версия Python: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error("Требуется Python 3.8 или выше!")
        return False
    
    print_success("Версия Python подходит")
    return True

def find_free_port():
    """Поиск свободного порта"""
    sock = socket.socket()
    sock.bind(('', 0))
    port = sock.getsockname()[1]
    sock.close()
    return port

def install_packages_offline():
    """Установка пакетов из локальной папки"""
    print_header("УСТАНОВКА ПАКЕТОВ (ОФФЛАЙН)")
    
    packages_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'offline_packages')
    
    if not os.path.exists(packages_folder):
        print_warning("Папка offline_packages не найдена!")
        print("Сначала выполните: python download_packages_for_offline.py")
        print("\nПопытка установки из интернета...")
        return install_packages_online()
    
    # Команда для установки из локальной папки
    cmd = [
        sys.executable, '-m', 'pip', 'install',
        '--no-index',
        '--find-links', packages_folder,
        '-r', 'requirements.txt',
        '--quiet'
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print_success("Пакеты установлены из локальной папки")
        return True
    except subprocess.CalledProcessError as e:
        print_warning("Не удалось установить из локальной папки")
        print("Попытка установки из интернета...")
        return install_packages_online()

def install_packages_online():
    """Установка пакетов из интернета"""
    cmd = [
        sys.executable, '-m', 'pip', 'install',
        '-r', 'requirements.txt',
        '--quiet'
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print_success("Пакеты установлены из интернета")
        return True
    except subprocess.CalledProcessError as e:
        print_error("Не удалось установить пакеты!")
        print(f"Ошибка: {e.stderr}")
        return False

def check_jupyter_installed():
    """Проверка установлен ли Jupyter"""
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'jupyter', '--version'],
            capture_output=True,
            text=True
        )
        return True
    except:
        return False

def launch_jupyter(port):
    """Запуск Jupyter Notebook"""
    print_header("ЗАПУСК JUPYTER NOTEBOOK")
    
    # Путь к текущей папке
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Команда для запуска Jupyter
    cmd = [
        sys.executable, '-m', 'notebook',
        '--port', str(port),
        '--ip', '127.0.0.1',
        '--no-browser',
        '--quiet'
    ]
    
    # Запускаем Jupyter в отдельном процессе
    process = subprocess.Popen(
        cmd,
        cwd=current_dir,
        creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0
    )
    
    return process, current_dir

def open_browser(port):
    """Открытие браузера с Jupyter"""
    print_header("ОТКРЫТИЕ БРАУЗЕРА")
    
    url = f"http://127.0.0.1:{port}/"
    print(f"URL: {url}")
    
    # Ждём немного пока Jupyter запустится
    time.sleep(3)
    
    # Пробуем открыть браузер
    try:
        # Пробуем разные браузеры
        browsers = ['chrome', 'firefox', 'edge', 'default']
        
        for browser_name in browsers:
            try:
                browser = webbrowser.get(browser_name)
                if browser.open(url):
                    print_success(f"Браузер открыт ({browser_name})")
                    return True
            except:
                continue
        
        # Если ни один браузер не подошёл, пробуем стандартный
        if webbrowser.open(url):
            print_success("Браузер открыт")
            return True
            
    except Exception as e:
        print_warning(f"Не удалось открыть браузер автоматически: {e}")
    
    print("\n" + "="*80)
    print("ОТКРОЙТЕ БРАУЗЕР ВРУЧНУЮ И ПЕРЕЙДИТЕ ПО ССЫЛКЕ:")
    print(f"   {url}")
    print("="*80)
    
    return False

def show_instructions():
    """Показ инструкций"""
    print_header("ИНСТРУКЦИЯ ПО ИСПОЛЬЗОВАНИЮ")
    
    instructions = """
1. В браузере откроется список файлов лабораторных работ

2. Откройте любую лабораторную работу (файл .ipynb)

3. Для выполнения всех ячеек выберите в меню:
   Kernel → Restart & Run All

4. Для сохранения результатов:
   File → Save and Checkpoint (или Ctrl+S)

5. Для экспорта в PDF:
   File → Download as → PDF via LaTeX

6. Для остановки сервера:
   - Закройте окно Jupyter
   - Или нажмите Ctrl+C в этом окне
"""
    
    print(instructions)

def main():
    """Основная функция"""
    print_header("ЛОКАЛЬНОЕ РАЗВЁРТЫВАНИЕ ЛАБОРАТОРНЫХ РАБОТ")
    print("Вариант 11: Прогнозирование цен на мобильный телефон")
    
    # Проверка Python
    if not check_python_version():
        input("\nНажмите Enter для выхода...")
        return
    
    # Проверка Jupyter
    if not check_jupyter_installed():
        print_warning("Jupyter не установлен. Установка...")
        if not install_packages_offline():
            print_error("Не удалось установить пакеты!")
            input("\nНажмите Enter для выхода...")
            return
        print_success("Jupyter установлен")
    
    # Поиск свободного порта
    port = find_free_port()
    print(f"Используемый порт: {port}")
    
    # Запуск Jupyter
    process, current_dir = launch_jupyter(port)
    
    # Открытие браузера
    open_browser(port)
    
    # Показ инструкций
    show_instructions()
    
    # Ожидание завершения
    print_header("СЕРВЕР ЗАПУЩЕН")
    print(f"📁 Папка проекта: {current_dir}")
    print(f"🌐 URL: http://127.0.0.1:{port}/")
    print("\nДля остановки сервера нажмите Ctrl+C")
    print("="*80 + "\n")
    
    try:
        process.wait()
    except KeyboardInterrupt:
        print("\n" + "="*80)
        print_success("Сервер остановлен")
        print("="*80)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print_error(f"Ошибка: {e}")
        import traceback
        traceback.print_exc()
        input("\nНажмите Enter для выхода...")
