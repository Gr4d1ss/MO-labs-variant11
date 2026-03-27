# -*- coding: utf-8 -*-
"""Проверка всех лабораторных работ"""
import sys
sys.path.insert(0, '.')

print("=" * 60)
print("ПРОВЕРКА ЛАБОРАТОРНЫХ РАБОТ")
print("=" * 60)

# Тест Лабораторной 2
print("\n[ЛАБ 2] Сэмплинг...")
try:
    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    
    df = pd.read_csv('train.csv')
    sample_100 = df.sample(n=100, random_state=42)
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Проверка 19-го блока
    if 'df' not in locals() or 'sample_100' not in locals():
        print("  ✗ Ошибка: переменные не определены")
    else:
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        df['price_range'].value_counts().sort_index().plot(kind='bar', ax=axes[0, 0])
        sample_100['price_range'].value_counts().sort_index().plot(kind='bar', ax=axes[0, 1])
        y_train.value_counts().sort_index().plot(kind='bar', ax=axes[1, 0])
        y_test.value_counts().sort_index().plot(kind='bar', ax=axes[1, 1])
        plt.tight_layout()
        plt.savefig('test_lab2.png', dpi=300)
        plt.close()
        print("  ✓ Лаб 2: OK")
except Exception as e:
    print(f"  ✗ Лаб 2: {e}")

# Тест Лабораторных 5-7
print("\n[ЛАБ 5-7] Предобработка...")
try:
    from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
    from sklearn.feature_selection import SelectKBest, f_classif, mutual_info_classif
    
    df = pd.read_csv('train.csv')
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    
    # SelectKBest
    selector = SelectKBest(score_func=f_classif, k='all')
    selector.fit(X, y)
    
    # Mutual Information
    mi_scores = mutual_info_classif(X, y, random_state=42)
    
    # Scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    print("  ✓ Лаб 5-7: OK")
except Exception as e:
    print(f"  ✗ Лаб 5-7: {e}")

# Тест Лабораторных 9-13
print("\n[ЛАБ 9-13] Модели МО...")
try:
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier, BaggingClassifier, GradientBoostingClassifier, StackingClassifier
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.neural_network import MLPClassifier
    from sklearn.metrics import accuracy_score
    
    df = pd.read_csv('train.csv')
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)
    
    # Быстрый тест моделей
    models = {
        'LogReg': LogisticRegression(max_iter=200, random_state=42),
        'DecisionTree': DecisionTreeClassifier(max_depth=5, random_state=42),
        'RandomForest': RandomForestClassifier(n_estimators=10, random_state=42)
    }
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test[:50])
        acc = accuracy_score(y_test[:50], pred)
    
    print("  ✓ Лаб 9-13: OK")
except Exception as e:
    print(f"  ✗ Лаб 9-13: {e}")

# Тест Лабораторных 14-16
print("\n[ЛАБ 14-16] Нейросети, Кластеризация, Ассоциации...")
try:
    from sklearn.neural_network import MLPClassifier
    from sklearn.cluster import KMeans
    from sklearn.decomposition import PCA
    from mlxtend.frequent_patterns import apriori, association_rules
    
    # MLP
    mlp = MLPClassifier(hidden_layer_sizes=(20,), max_iter=100, random_state=42)
    mlp.fit(X_train[:100], y_train[:100])
    
    # KMeans
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled[:100])
    
    # Association rules
    df_binary = pd.DataFrame()
    for col in df.columns:
        if col == 'price_range':
            continue
        if df[col].dtype in [np.int64, np.float64]:
            median_val = df[col].median()
            df_binary[col + '_high'] = (df[col] > median_val).astype(bool)
    
    price_dummies = pd.get_dummies(df['price_range'], prefix='price')
    for col in price_dummies.columns:
        df_binary[col] = price_dummies[col].astype(bool)
    
    frequent_itemsets = apriori(df_binary, min_support=0.1, use_colnames=True, verbose=0)
    rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.5)
    
    print("  ✓ Лаб 14-16: OK")
except Exception as e:
    print(f"  ✗ Лаб 14-16: {e}")

print("\n" + "=" * 60)
print("ПРОВЕРКА ЗАВЕРШЕНА")
print("=" * 60)
