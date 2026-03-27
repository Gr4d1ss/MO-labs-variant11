# -*- coding: utf-8 -*-
"""Тест 19-го блока Лабораторной 2"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("Загрузка данных...")
df = pd.read_csv('train.csv')
print(f"Данные: {df.shape}")

print("Создание выборок...")
sample_100 = df.sample(n=100, random_state=42)
X = df.drop('price_range', axis=1)
y = df['price_range']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("Создание графика (19-й блок)...")
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

df['price_range'].value_counts().sort_index().plot(kind='bar', ax=axes[0, 0], color='skyblue')
axes[0, 0].set_title('General population')
axes[0, 0].set_xlabel('Price range')
axes[0, 0].set_ylabel('Count')

sample_100['price_range'].value_counts().sort_index().plot(kind='bar', ax=axes[0, 1], color='lightgreen')
axes[0, 1].set_title('Random sample (100)')
axes[0, 1].set_xlabel('Price range')
axes[0, 1].set_ylabel('Count')

y_train.value_counts().sort_index().plot(kind='bar', ax=axes[1, 0], color='salmon')
axes[1, 0].set_title('Train set')
axes[1, 0].set_xlabel('Price range')
axes[1, 0].set_ylabel('Count')

y_test.value_counts().sort_index().plot(kind='bar', ax=axes[1, 1], color='plum')
axes[1, 1].set_title('Test set')
axes[1, 1].set_xlabel('Price range')
axes[1, 1].set_ylabel('Count')

plt.tight_layout()
plt.savefig('sampling_comparison.png', dpi=300)
plt.close()

print("SUCCESS: 19-th block executed successfully!")
print(f"File saved: sampling_comparison.png")
