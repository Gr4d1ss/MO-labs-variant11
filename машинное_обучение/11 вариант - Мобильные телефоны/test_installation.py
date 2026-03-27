# -*- coding: utf-8 -*-
"""
Проверка установки после переноса на другую систему
Запустите: python test_installation.py
"""

print("=" * 60)
print("ПРОВЕРКА УСТАНОВКИ ЛАБОРАТОРНЫХ РАБОТ")
print("Вариант 11: Прогнозирование цен на мобильный телефон")
print("=" * 60)

errors = []

# 1. Проверка библиотек
print("\n[1/5] Проверка библиотек...")
try:
    import pandas as pd
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')  # Для работы без GUI
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier
    import mlxtend
    print("    ✓ Все библиотеки импортированы")
except Exception as e:
    errors.append(f"Ошибка импорта: {e}")
    print(f"    ✗ Ошибка: {e}")

# 2. Проверка данных
print("\n[2/5] Проверка данных...")
try:
    df = pd.read_csv('train.csv')
    print(f"    ✓ Данные загружены: {df.shape}")
    print(f"    ✓ Столбцы: {len(df.columns)}")
except Exception as e:
    errors.append(f"Ошибка данных: {e}")
    print(f"    ✗ Ошибка: {e}")
    print(f"    Подсказка: Убедитесь, что train.csv в папке проекта")

# 3. Проверка предобработки
print("\n[3/5] Проверка предобработки...")
try:
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    print(f"    ✓ Масштабирование выполнено: {X_scaled.shape}")
except Exception as e:
    errors.append(f"Ошибка предобработки: {e}")
    print(f"    ✗ Ошибка: {e}")

# 4. Проверка разделения
print("\n[4/5] Проверка разделения на выборки...")
try:
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"    ✓ Train: {X_train.shape}, Test: {X_test.shape}")
except Exception as e:
    errors.append(f"Ошибка разделения: {e}")
    print(f"    ✗ Ошибка: {e}")

# 5. Проверка моделей
print("\n[5/5] Проверка моделей...")
try:
    # Логистическая регрессия
    log_reg = LogisticRegression(max_iter=200, random_state=42)
    log_reg.fit(X_train, y_train)
    print(f"    ✓ Логистическая регрессия обучена")
    
    # Случайный лес
    rf = RandomForestClassifier(n_estimators=10, random_state=42)
    rf.fit(X_train, y_train)
    print(f"    ✓ Случайный лес обучен")
    
except Exception as e:
    errors.append(f"Ошибка моделей: {e}")
    print(f"    ✗ Ошибка: {e}")

# Итоги
print("\n" + "=" * 60)
if len(errors) == 0:
    print("✅ ВСЁ РАБОТАЕТ КОРРЕКТНО!")
    print("\nМожете запускать Jupyter Notebook:")
    print("   jupyter notebook")
else:
    print(f"⚠️ НАЙДЕНО ОШИБОК: {len(errors)}")
    for err in errors:
        print(f"   - {err}")
    print("\nУстраните ошибки перед запуском лабораторных работ.")
print("=" * 60)
