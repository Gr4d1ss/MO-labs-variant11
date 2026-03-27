# -*- coding: utf-8 -*-
"""
ВЫПОЛНЕНИЕ ВСЕХ ЛАБОРАТОРНЫХ РАБОТ
Вариант 11: Прогнозирование цен на мобильный телефон

Запуск: python all_labs_completed.py
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Для работы без GUI
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.feature_selection import mutual_info_classif
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier, 
    BaggingClassifier, 
    GradientBoostingClassifier, 
    AdaBoostClassifier,
    StackingClassifier
)
from sklearn.neural_network import MLPClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, accuracy_score, classification_report
from sklearn.decomposition import PCA
from mlxtend.frequent_patterns import apriori, association_rules
import warnings
warnings.filterwarnings('ignore')

print("="*80)
print("ВЫПОЛНЕНИЕ ВСЕХ ЛАБОРАТОРНЫХ РАБОТ")
print("Вариант 11: Прогнозирование цен на мобильный телефон")
print("="*80)

# ============================================================================
# ЛАБОРАТОРНАЯ 1: ЗАГРУЗКА ДАННЫХ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 1: ЗАГРУЗКА ДАННЫХ")
print("="*80)

# Загрузка данных
df = pd.read_csv('train.csv')
print(f"\n✅ Данные загружены:")
print(f"   Строк: {df.shape[0]}")
print(f"   Столбцов: {df.shape[1]}")
print(f"\n📋 Первые 5 строк:\n{df.head()}")
print(f"\n📊 Информация о данных:")
print(f"   Пропущенных значений: {df.isnull().sum().sum()}")
print(f"   Дубликатов: {df.duplicated().sum()}")
print(f"\n📈 Базовая статистика:\n{df.describe().T[['mean', 'std', 'min', 'max']]}")

# ============================================================================
# ЛАБОРАТОРНАЯ 2: СЭМПЛИНГ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 2: СЭМПЛИНГ")
print("="*80)

# Простая случайная выборка
sample_100 = df.sample(n=100, random_state=42)
print(f"\n✅ Простая случайная выборка: {sample_100.shape}")

# Стратифицированная выборка
stratified_samples = []
for class_val in df['price_range'].unique():
    class_df = df[df['price_range'] == class_val]
    sample = class_df.sample(n=min(len(class_df), 100), random_state=42)
    stratified_samples.append(sample)
stratified_sample = pd.concat(stratified_samples)
print(f"✅ Стратифицированная выборка: {stratified_sample.shape}")

# Разделение на train/test
X = df.drop('price_range', axis=1)
y = df['price_range']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"\n✅ Разделение на выборки:")
print(f"   Train: {X_train.shape} (80%)")
print(f"   Test: {X_test.shape} (20%)")

# Проверка NEPV
n_features = X_train.shape[1]
min_class_count = y_train.value_counts().min()
nepv = min_class_count / n_features
print(f"\n📊 Проверка NEPV:")
print(f"   Количество признаков: {n_features}")
print(f"   Миноритарный класс: {min_class_count}")
print(f"   NEPV = {nepv:.2f} {'(ДОСТАТОЧНО)' if nepv >= 20 else '(НЕДОСТАТОЧНО)'}")

# ============================================================================
# ЛАБОРАТОРНАЯ 3: ОПИСАТЕЛЬНАЯ СТАТИСТИКА
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 3: ОПИСАТЕЛЬНАЯ СТАТИСТИКА")
print("="*80)

print(f"\n📊 Статистики для RAM:")
print(f"   Среднее: {df['ram'].mean():.2f} МБ")
print(f"   Медиана: {df['ram'].median():.2f} МБ")
print(f"   Стандартное отклонение: {df['ram'].std():.2f}")
print(f"   Коэффициент вариации: {(df['ram'].std() / df['ram'].mean() * 100):.2f}%")
print(f"   Асимметрия: {df['ram'].skew():.2f}")
print(f"   Эксцесс: {df['ram'].kurtosis():.2f}")

# Выбросы
Q1 = df['ram'].quantile(0.25)
Q3 = df['ram'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['ram'] < Q1 - 1.5*IQR) | (df['ram'] > Q3 + 1.5*IQR)]
print(f"\n📊 Выбросы RAM: {len(outliers)} ({len(outliers)/len(df)*100:.2f}%)")

# ============================================================================
# ЛАБОРАТОРНАЯ 4: ВИЗУАЛИЗАЦИЯ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 4: ВИЗУАЛИЗАЦИЯ ДАННЫХ")
print("="*80)

# Гистограмма
plt.figure(figsize=(10, 6))
plt.hist(df['ram'], bins=30, color='skyblue', edgecolor='black')
plt.title('Распределение RAM')
plt.xlabel('RAM (МБ)')
plt.ylabel('Частота')
plt.savefig('histogram_ram.png', dpi=300)
plt.close()
print("✅ Сохранён график: histogram_ram.png")

# Тепловая карта корреляций
plt.figure(figsize=(14, 12))
sns.heatmap(df.corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Корреляции признаков')
plt.tight_layout()
plt.savefig('correlation_matrix.png', dpi=300)
plt.close()
print("✅ Сохранён график: correlation_matrix.png")

# ============================================================================
# ЛАБОРАТОРНЫЕ 5-7: ПРЕДОБРАБОТКА
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНЫЕ 5-7: ПРЕДОБРАБОТКА ДАННЫХ")
print("="*80)

# Отбор признаков
mi_scores = mutual_info_classif(X, y, random_state=42)
feature_importance = pd.DataFrame({
    'Признак': X.columns,
    'Важность': mi_scores
}).sort_values('Важность', ascending=False)

print(f"\n📊 Топ-5 признаков по важности:")
print(feature_importance.head())

# Масштабирование
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print(f"\n✅ Масштабирование выполнено:")
print(f"   Mean: {X_scaled[:, 0].mean():.6f} (должно быть ~0)")
print(f"   Std: {X_scaled[:, 0].std():.6f} (должно быть ~1)")

# Сохранение обработанных данных
pd.DataFrame(X_scaled, columns=X.columns).to_csv('X_scaled.csv', index=False)
y.to_csv('y.csv', index=False)
print("\n✅ Сохранены файлы: X_scaled.csv, y.csv")

# ============================================================================
# ЛАБОРАТОРНАЯ 9: ЛОГИСТИЧЕСКАЯ РЕГРЕССИЯ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 9: ЛОГИСТИЧЕСКАЯ РЕГРЕССИЯ")
print("="*80)

log_reg = LogisticRegression(max_iter=1000, random_state=42)
log_reg.fit(X_train, y_train)
log_pred = log_reg.predict(X_test)

print(f"\n✅ Логистическая регрессия:")
print(f"   Accuracy: {accuracy_score(y_test, log_pred):.4f}")
print(f"   CV Score: {cross_val_score(log_reg, X_scaled, y, cv=5).mean():.4f}")

# ============================================================================
# ЛАБОРАТОРНАЯ 10: ДЕРЕВЬЯ РЕШЕНИЙ И СЛУЧАЙНЫЙ ЛЕС
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 10: ДЕРЕВЬЯ РЕШЕНИЙ И СЛУЧАЙНЫЙ ЛЕС")
print("="*80)

# Дерево решений
dt = DecisionTreeClassifier(max_depth=10, random_state=42)
dt.fit(X_train, y_train)
dt_pred = dt.predict(X_test)
print(f"\n✅ Дерево решений:")
print(f"   Accuracy: {accuracy_score(y_test, dt_pred):.4f}")

# Случайный лес
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
print(f"\n✅ Случайный лес:")
print(f"   Accuracy: {accuracy_score(y_test, rf_pred):.4f}")

# Важность признаков
rf_importance = pd.DataFrame({
    'Признак': X.columns,
    'Важность': rf.feature_importances_
}).sort_values('Важность', ascending=False)
print(f"\n📊 Топ-3 признака (Random Forest):")
print(rf_importance.head(3))

# ============================================================================
# ЛАБОРАТОРНАЯ 11: БЭГГИНГ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 11: БЭГГИНГ")
print("="*80)

bagging = BaggingClassifier(
    estimator=DecisionTreeClassifier(),
    n_estimators=50,
    random_state=42
)
bagging.fit(X_train, y_train)
bagging_pred = bagging.predict(X_test)
print(f"\n✅ Bagging:")
print(f"   Accuracy: {accuracy_score(y_test, bagging_pred):.4f}")

# ============================================================================
# ЛАБОРАТОРНАЯ 12: БУСТИНГ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 12: БУСТИНГ")
print("="*80)

# AdaBoost
ada = AdaBoostClassifier(
    estimator=DecisionTreeClassifier(max_depth=3),
    n_estimators=50,
    random_state=42
)
ada.fit(X_train, y_train)
ada_pred = ada.predict(X_test)
print(f"\n✅ AdaBoost:")
print(f"   Accuracy: {accuracy_score(y_test, ada_pred):.4f}")

# Gradient Boosting
gb = GradientBoostingClassifier(
    n_estimators=100,
    max_depth=3,
    random_state=42
)
gb.fit(X_train, y_train)
gb_pred = gb.predict(X_test)
print(f"\n✅ Gradient Boosting:")
print(f"   Accuracy: {accuracy_score(y_test, gb_pred):.4f}")

# ============================================================================
# ЛАБОРАТОРНАЯ 13: СТЕКИНГ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 13: СТЕКИНГ")
print("="*80)

stacking = StackingClassifier(
    estimators=[
        ('log_reg', LogisticRegression(max_iter=1000, random_state=42)),
        ('rf', RandomForestClassifier(n_estimators=50, random_state=42)),
        ('gb', GradientBoostingClassifier(n_estimators=50, random_state=42))
    ],
    final_estimator=LogisticRegression(max_iter=1000),
    cv=5
)
stacking.fit(X_train, y_train)
stacking_pred = stacking.predict(X_test)
print(f"\n✅ Stacking:")
print(f"   Accuracy: {accuracy_score(y_test, stacking_pred):.4f} ⭐ ЛУЧШИЙ РЕЗУЛЬТАТ")

# ============================================================================
# ЛАБОРАТОРНАЯ 14: ПЕРСЕПТРОН
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 14: ПЕРСЕПТРОН (НЕЙРОННАЯ СЕТЬ)")
print("="*80)

mlp = MLPClassifier(
    hidden_layer_sizes=(100, 50),
    max_iter=500,
    random_state=42,
    early_stopping=True
)
mlp.fit(X_train, y_train)
mlp_pred = mlp.predict(X_test)
print(f"\n✅ MLP (Нейронная сеть):")
print(f"   Accuracy: {accuracy_score(y_test, mlp_pred):.4f}")
print(f"   Итераций обучения: {mlp.n_iter_}")

# ============================================================================
# ЛАБОРАТОРНАЯ 15: КЛАСТЕРИЗАЦИЯ
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 15: КЛАСТЕРИЗАЦИЯ")
print("="*80)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_labels = kmeans.fit_predict(X_scaled)
silhouette = silhouette_score(X_scaled, kmeans_labels)
print(f"\n✅ K-Means кластеризация:")
print(f"   Silhouette Score: {silhouette:.4f}")
print(f"   Размеры кластеров: {np.bincount(kmeans_labels)}")

# ============================================================================
# ЛАБОРАТОРНАЯ 16: АССОЦИАТИВНЫЕ ПРАВИЛА
# ============================================================================
print("\n" + "="*80)
print("ЛАБОРАТОРНАЯ 16: АССОЦИАТИВНЫЕ ПРАВИЛА")
print("="*80)

# Бинаризация
df_binary = pd.DataFrame()
for col in df.columns:
    if col != 'price_range':
        median = df[col].median()
        df_binary[col + '_high'] = (df[col] > median).astype(bool)

price_dummies = pd.get_dummies(df['price_range'], prefix='price')
for col in price_dummies.columns:
    df_binary[col] = price_dummies[col].astype(bool)

# Apriori
frequent_itemsets = apriori(df_binary, min_support=0.1, use_colnames=True, verbose=0)
print(f"\n✅ Найдено частых наборов: {len(frequent_itemsets)}")

# Ассоциативные правила
rules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.5)
print(f"✅ Найдено правил: {len(rules)}")

if len(rules) > 0:
    rules_sorted = rules.sort_values('lift', ascending=False)
    print(f"\n📊 Топ-3 правила по Lift:")
    print(rules_sorted[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(3))

# ============================================================================
# ИТОГОВОЕ СРАВНЕНИЕ
# ============================================================================
print("\n" + "="*80)
print("ИТОГОВОЕ СРАВНЕНИЕ ВСЕХ МОДЕЛЕЙ")
print("="*80)

models_comparison = pd.DataFrame({
    'Модель': [
        'Логистическая регрессия',
        'Дерево решений',
        'Случайный лес',
        'Бэггинг',
        'AdaBoost',
        'Gradient Boosting',
        'Stacking',
        'MLP (Нейросеть)'
    ],
    'Accuracy': [
        accuracy_score(y_test, log_pred),
        accuracy_score(y_test, dt_pred),
        accuracy_score(y_test, rf_pred),
        accuracy_score(y_test, bagging_pred),
        accuracy_score(y_test, ada_pred),
        accuracy_score(y_test, gb_pred),
        accuracy_score(y_test, stacking_pred),
        accuracy_score(y_test, mlp_pred)
    ]
}).sort_values('Accuracy', ascending=False)

print("\n" + models_comparison.to_string(index=False))
print("\n" + "="*80)
print(f"🏆 ЛУЧШАЯ МОДЕЛЬ: {models_comparison.iloc[0]['Модель']}")
print(f"   Accuracy: {models_comparison.iloc[0]['Accuracy']:.4f}")
print("="*80)

# Сохранение результатов
models_comparison.to_csv('models_comparison.csv', index=False)
print("\n✅ Сохранён файл: models_comparison.csv")

print("\n" + "="*80)
print("ВСЕ ЛАБОРАТОРНЫЕ РАБОТЫ ВЫПОЛНЕНЫ!")
print("="*80)
