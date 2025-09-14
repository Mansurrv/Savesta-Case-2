import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('geo_locations_astana_hackathon')
latitudes = data['lat'].values
longitudes = data['lng'].values

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    phi1 = np.radians(lat1)
    phi2 = np.radians(lat2)
    delta_phi = np.radians(lat2 - lat1)
    delta_lambda = np.radians(lon2 - lon1)
    
    a = np.sin(delta_phi/2)**2 + np.cos(phi1) * np.cos(phi2) * np.sin(delta_lambda/2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    distance = R * c
    return distance

distances = [haversine(latitudes[i], longitudes[i], latitudes[i+1], longitudes[i+1]) for i in range(len(data) - 1)]
speeds = np.array(distances) / np.ones(len(distances))  # Массив скоростей
speeds = np.append(speeds, np.nan)  # Добавляем NaN для последней строки
data['speed'] = speeds

speed_threshold_high = 100  # Порог для высокой скорости
speed_threshold_low = 5    # Порог для низкой скорости (например, пробки)

high_speed_anomalies = data[data['speed'] > speed_threshold_high]
low_speed_anomalies = data[data['speed'] < speed_threshold_low]

if not high_speed_anomalies.empty:
    print(f"Точки с высокой скоростью (> {speed_threshold_high} км/ч):")
    print(high_speed_anomalies[['lat', 'lng', 'speed']])
else:
    print("Нет точек с высокой скоростью, превышающей порог.")

if not low_speed_anomalies.empty:
    print(f"Точки с низкой скоростью (< {speed_threshold_low} км/ч):")
    print(low_speed_anomalies[['lat', 'lng', 'speed']])
else:
    print("Нет точек с низкой скоростью, меньше порога.")

plt.figure(figsize=(10, 6))
plt.plot(speeds, label="Скорость")
plt.axhline(speed_threshold_high, color='r', linestyle='--', label="Порог высокой скорости")
plt.axhline(speed_threshold_low, color='g', linestyle='--', label="Порог низкой скорости")
plt.legend()
plt.title("Аномалии в скорости (высокая и низкая скорость)")
plt.xlabel("Индекс точки")
plt.ylabel("Скорость (км/ч)")
plt.show()
