import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('geo_locations_astana_hackathon')
data['timestamp'] = pd.date_range(start='2025-01-01', periods=len(data), freq='min')

data['hour'] = data['timestamp'].dt.hour  
data['day_of_week'] = data['timestamp'].dt.dayofweek

hourly_counts = data['hour'].value_counts().sort_index()
weekday_counts = data['day_of_week'].value_counts().sort_index()

print("Частота поездок по часам суток:")
print(hourly_counts)

print("\nЧастота поездок по дням недели:")
print(weekday_counts)

heatmap_data = pd.pivot_table(data, values='randomized_id', index='day_of_week', columns='hour', aggfunc='count', fill_value=0)

sns.set(style="whitegrid")

plt.figure(figsize=(12, 8))
ax = sns.heatmap(
    heatmap_data, 
    cmap="YlGnBu", 
    annot=True,
    fmt="d",  
    annot_kws={"size": 12, "weight": "regular", "color": "black", "rotation": 90}, 
    linewidths=0.3,  
    linecolor='gray',  
    cbar_kws={'label': 'Количество поездок'} 
)

plt.title("Плотность поездок по часам суток и дням недели", fontsize=14, weight='regular') 
plt.xlabel("Час дня", fontsize=14, weight='regular') 
plt.ylabel("", fontsize=14, weight='regular')  

plt.xticks(ticks=np.arange(0, 24), labels=np.arange(0, 24), fontsize=2, rotation=45)  
plt.yticks(ticks=np.arange(0, 7), labels=['Пон', 'Втр', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'], fontsize=12)

plt.tight_layout()  
plt.show()
