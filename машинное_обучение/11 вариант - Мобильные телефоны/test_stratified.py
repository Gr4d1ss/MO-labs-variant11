# -*- coding: utf-8 -*-
import pandas as pd

df = pd.read_csv('train.csv')
print(f"Данные: {df.shape}")
print(f"Столбцы: {df.columns.tolist()}")

stratified_samples = []
for class_val in df['price_range'].unique():
    class_df = df[df['price_range'] == class_val]
    sample = class_df.sample(n=min(len(class_df), 100), random_state=42)
    stratified_samples.append(sample)

stratified_sample = pd.concat(stratified_samples, ignore_index=True)
print(f"\nСтратифицированная выборка: {stratified_sample.shape}")
print(stratified_sample['price_range'].value_counts().sort_index())
print('OK')
