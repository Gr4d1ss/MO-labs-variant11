"""
Тестирование всех лабораторных работ
"""
import sys

print("=" * 60)
print("ТЕСТИРОВАНИЕ ЛАБОРАТОРНЫХ РАБОТ")
print("=" * 60)

# Тест Лабораторной 1
print("\n[1/7] Лабораторная 1 - Загрузка данных...")
try:
    import pandas as pd
    df = pd.read_csv('train.csv')
    assert df.shape[0] > 0
    assert 'price_range' in df.columns
    print(f"   ✓ Данные загружены: {df.shape}")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторной 2
print("\n[2/7] Лабораторная 2 - Сэмплинг...")
try:
    import numpy as np
    from sklearn.model_selection import train_test_split
    
    sample = df.sample(n=100, random_state=42)
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"   ✓ Выборки созданы: train={X_train.shape}, test={X_test.shape}")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторной 3
print("\n[3/7] Лабораторная 3 - Описательная статистика...")
try:
    mean_val = df['ram'].mean()
    median_val = df['ram'].median()
    std_val = df['ram'].std()
    print(f"   ✓ Статистики рассчитаны: mean={mean_val:.2f}, std={std_val:.2f}")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторной 4
print("\n[4/7] Лабораторная 4 - Визуализация...")
try:
    import matplotlib
    matplotlib.use('Agg')  # Без отображения
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    fig, ax = plt.subplots()
    ax.hist(df['ram'], bins=20)
    plt.close()
    print(f"   ✓ Графики создаются корректно")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторных 5-7
print("\n[5/7] Лабораторные 5-7 - Предобработка...")
try:
    from sklearn.preprocessing import StandardScaler, MinMaxScaler
    from sklearn.feature_selection import SelectKBest, f_classif
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    selector = SelectKBest(score_func=f_classif, k=10)
    X_selected = selector.fit_transform(X, y)
    print(f"   ✓ Масштабирование и отбор признаков работают")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторных 9-13
print("\n[6/7] Лабораторные 9-13 - Модели МО...")
try:
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.metrics import accuracy_score
    
    # Быстрый тест на маленькой выборке
    X_train_sub, _, y_train_sub, _ = train_test_split(X_train, y_train, train_size=100, random_state=42)
    
    models = {
        'LogReg': LogisticRegression(max_iter=200, random_state=42),
        'DecisionTree': DecisionTreeClassifier(random_state=42, max_depth=5),
        'RandomForest': RandomForestClassifier(n_estimators=10, random_state=42)
    }
    
    for name, model in models.items():
        model.fit(X_train_sub, y_train_sub)
        pred = model.predict(X_test[:50])
        acc = accuracy_score(y_test[:50], pred)
        print(f"   ✓ {name}: accuracy={acc:.2f}")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

# Тест Лабораторных 14-16
print("\n[7/7] Лабораторные 14-16 - Нейросети, Кластеризация, Ассоциации...")
try:
    from sklearn.neural_network import MLPClassifier
    from sklearn.cluster import KMeans
    from mlxtend.frequent_patterns import apriori
    
    # MLP
    mlp = MLPClassifier(hidden_layer_sizes=(20,), max_iter=100, random_state=42)
    mlp.fit(X_train_sub, y_train_sub)
    print(f"   ✓ MLP обучена")
    
    # KMeans
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    print(f"   ✓ KMeans кластеризация работает")
    
    # Бинаризация для ассоциативных правил
    df_binary = (df > df.median()).astype(int)
    print(f"   ✓ Ассоциативные правила (данные подготовлены)")
except Exception as e:
    print(f"   ✗ Ошибка: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ ВСЕ ЛАБОРАТОРНЫЕ РАБОТЫ ГОТОВЫ К ВЫПОЛНЕНИЮ!")
print("=" * 60)
print("\nТеперь вы можете запустить Jupyter Notebook:")
print("   jupyter notebook")
print("\nИ последовательно выполнять файлы лабораторных работ.")
