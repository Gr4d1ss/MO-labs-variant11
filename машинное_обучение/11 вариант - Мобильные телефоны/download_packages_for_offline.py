# -*- coding: utf-8 -*-
"""
СКРИПТ ДЛЯ ЗАГРУЗКИ ВСЕХ НЕОБХОДИМЫХ ПАКЕТОВ ДЛЯ ОФФЛАЙН УСТАНОВКИ
Запуск: python download_packages_for_offline.py
"""

import os
import subprocess
import sys

# Папка для сохранения пакетов
PACKAGES_FOLDER = r"offline_packages"

# Создаём папку
if not os.path.exists(PACKAGES_FOLDER):
    os.makedirs(PACKAGES_FOLDER)
    print(f"✅ Создана папка для пакетов: {PACKAGES_FOLDER}")

# Список всех необходимых пакетов
packages = [
    # Основные
    'pandas',
    'numpy',
    'matplotlib',
    'seaborn',
    'scikit-learn',
    'mlxtend',
    
    # Jupyter
    'jupyter',
    'jupyterlab',
    'ipykernel',
    'notebook',
    
    # Дополнительные зависимости
    'scipy',
    'python-dateutil',
    'pytz',
    'six',
    'cycler',
    'kiwisolver',
    'packaging',
    'pyparsing',
    'fonttools',
    'pillow',
    'tornado',
    'jinja2',
    'markupsafe',
    'pygments',
    'ipython',
    'jedi',
    'matplotlib-inline',
    'prompt-toolkit',
    'traitlets',
    'decorator',
    'pickleshare',
    'backcall',
    'stack-data',
    'asttokens',
    'executing',
    'pure-eval',
    'wcwidth',
    'parso',
    'jupyter-core',
    'jupyter-client',
    'nbformat',
    'nbconvert',
    'ipywidgets',
    'widgetsnbextension',
    'jupyterlab-widgets',
    'comm',
    'debugpy',
    'nest-asyncio',
    'psutil',
    'pyzmq',
    'argon2-cffi',
    'bleach',
    'defusedxml',
    'jupyterlab-pygments',
    'mistune',
    'pandocfilters',
    'tinycss2',
    'webencodings',
    'fastjsonschema',
    'jsonschema',
    'attrs',
    'jsonschema-specifications',
    'referencing',
    'rpds-py',
    'platformdirs',
    'argon2-cffi-bindings',
    'cffi',
    'pycparser',
    'soupsieve',
    'beautifulsoup4',
    'lxml',
    'html5lib',
    'webcolors',
    'fqdn',
    'isoduration',
    'uri-template',
    'rfc3339-validator',
    'rfc3986-validator',
    'arrow',
    'types-python-dateutil',
    'backports.zoneinfo',
]

print("="*80)
print("ЗАГРУЗКА ПАКЕТОВ ДЛЯ ОФФЛАЙН УСТАНОВКИ")
print("="*80)
print(f"\n📁 Папка для пакетов: {os.path.abspath(PACKAGES_FOLDER)}")
print(f"📦 Всего пакетов: {len(packages)}")
print("\n⏳ Это может занять несколько минут...\n")

# Команда pip для скачивания пакетов
cmd = [
    sys.executable, '-m', 'pip', 'download',
    '--dest', PACKAGES_FOLDER,
    '--python-version', '3',
    '--only-binary=:all:',
] + packages

try:
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    
    # Считаем количество скачанных файлов
    downloaded_files = os.listdir(PACKAGES_FOLDER)
    
    print("\n" + "="*80)
    print("✅ ЗАГРУЗКА ЗАВЕРШЕНА!")
    print("="*80)
    print(f"\n📦 Скачано файлов: {len(downloaded_files)}")
    print(f"📁 Путь к пакетам: {os.path.abspath(PACKAGES_FOLDER)}")
    print(f"\n💾 Общий размер: {sum(os.path.getsize(os.path.join(PACKAGES_FOLDER, f)) for f in downloaded_files) / (1024*1024):.2f} МБ")
    print("\n" + "="*80)
    print("ТЕПЕРЬ ВЫ МОЖЕТЕ УСТАНОВИТЬ ПАКЕТЫ БЕЗ ИНТЕРНЕТА:")
    print("="*80)
    print(f"\n   pip install --no-index --find-links={PACKAGES_FOLDER} -r requirements.txt")
    print("\n" + "="*80)
    
except subprocess.CalledProcessError as e:
    print(f"\n❌ Ошибка при загрузке: {e}")
    print(f"Вывод: {e.stderr}")
except Exception as e:
    print(f"\n❌ Ошибка: {e}")

input("\nНажмите Enter для выхода...")
