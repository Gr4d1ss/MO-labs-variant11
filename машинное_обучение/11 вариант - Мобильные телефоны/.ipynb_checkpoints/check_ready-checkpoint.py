"""
Проверка готовности проекта к запуску
"""
import os
import sys

print("=" * 60)
print("ПРОВЕРКА ГОТОВНОСТИ ПРОЕКТА")
print("=" * 60)

# Путь к папке проекта
project_path = r"C:\Users\ziler\Desktop\машинное_обучение\11 вариант - Мобильные телефоны"

print(f"\n📁 Папка проекта: {project_path}")
print(f"   Существует: {os.path.exists(project_path)}")

# Проверка файлов лабораторных работ
notebooks = [
    "Лабораторная 1 - Загрузка данных.ipynb",
    "Лабораторная 2 - Сэмплинг.ipynb",
    "Лабораторная 3 - Описательная статистика.ipynb",
    "Лабораторная 4 - Визуализация данных.ipynb",
    "Лабораторные 5-7 - Предобработка.ipynb",
    "Лабораторные 9-13 - Модели МО.ipynb",
    "Лабораторные 14-16 - Нейросети, Кластеризация, Ассоциации.ipynb"
]

print("\n📚 Файлы лабораторных работ:")
all_notebooks_exist = True
for nb in notebooks:
    exists = os.path.exists(os.path.join(project_path, nb))
    status = "✓" if exists else "✗"
    print(f"   {status} {nb}")
    if not exists:
        all_notebooks_exist = False

# Проверка данных
print("\n📊 Данные:")
train_csv_path = os.path.join(project_path, "train.csv")
if os.path.exists(train_csv_path):
    print(f"   ✓ train.csv найден")
    import pandas as pd
    df = pd.read_csv(train_csv_path)
    print(f"   Размер: {df.shape[0]} строк, {df.shape[1]} столбцов")
    print(f"   Столбцы: {', '.join(df.columns[:5])}...")
else:
    print(f"   ✗ train.csv НЕ найден")
    print(f"   Скачайте с: https://www.kaggle.com/iabhishekofficial/mobile-price-classification")

# Проверка библиотек
print("\n📦 Библиотеки:")
libraries = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'sklearn': 'sklearn',
    'plotly': 'plotly',
    'mlxtend': 'mlxtend'
}

all_libs_ok = True
for lib, import_name in libraries.items():
    try:
        __import__(import_name)
        print(f"   ✓ {lib}")
    except ImportError:
        print(f"   ✗ {lib} - НЕ УСТАНОВЛЕНА")
        all_libs_ok = False

# jupyter проверяем отдельно
try:
    import jupyter_core
    print(f"   ✓ jupyter")
except:
    print(f"   ✗ jupyter - НЕ УСТАНОВЛЕНА")

# Итог
print("\n" + "=" * 60)
print("ИТОГИ ПРОВЕРКИ")
print("=" * 60)

if all_notebooks_exist and os.path.exists(train_csv_path) and all_libs_ok:
    print("\n✅ ВСЁ ГОТОВО К ЗАПУСКУ!")
    print("\nДля запуска Jupyter Notebook выполните:")
    print(f"   cd \"{project_path}\"")
    print("   jupyter notebook")
else:
    print("\n⚠️ ТРЕБУЕТСЯ ПОДГОТОВКА:")
    if not all_notebooks_exist:
        print("   - Отсутствуют файлы лабораторных работ")
    if not os.path.exists(train_csv_path):
        print("   - Отсутствует файл train.csv (скачайте с Kaggle)")
    if not all_libs_ok:
        print("   - Не все библиотеки установлены")
        print("   Выполните: pip install pandas numpy matplotlib seaborn scikit-learn plotly mlxtend jupyter")

print("\n" + "=" * 60)
