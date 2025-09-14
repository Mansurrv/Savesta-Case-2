import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Загрузка данных
data = pd.read_csv('geo_locations_astana_hackathon')

# Преобразование координат в массив numpy
latitudes = data['lat'].values
longitudes = data['lng'].values

# Функция для вычисления расстояния между двумя точками (в км) на основе координат
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Радиус Земли в километрах
    phi1 = np.radians(lat1)
    phi2 = np.radians(lat2)
    delta_phi = np.radians(lat2 - lat1)
    delta_lambda = np.radians(lon2 - lon1)
    
    a = np.sin(delta_phi/2)**2 + np.cos(phi1) * np.cos(phi2) * np.sin(delta_lambda/2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    distance = R * c  # Возвращаем расстояние в километрах
    return distance

# Вычисляем расстояние между точками
distances = [haversine(latitudes[i], longitudes[i], latitudes[i+1], longitudes[i+1]) for i in range(len(data) - 1)]

# Для того, чтобы длина массива скоростей совпадала с количеством строк в data, добавим NaN для последней строки
speeds = np.array(distances) / np.ones(len(distances))  # Массив скоростей
speeds = np.append(speeds, np.nan)  # Добавляем NaN для последней строки

# Добавляем скорость в DataFrame
data['speed'] = speeds

# Аномалии в скорости: например, скорости выше 100 км/ч считаем аномальными
speed_threshold_high = 100  # Порог для высокой скорости
speed_threshold_low = 5    # Порог для низкой скорости (например, пробки)

# Фильтруем данные, чтобы найти аномалии в скорости
high_speed_anomalies = data[data['speed'] > speed_threshold_high]
low_speed_anomalies = data[data['speed'] < speed_threshold_low]

# Визуализируем аномалии в скорости
plt.figure(figsize=(10, 6))
plt.plot(speeds, label="Скорость")
plt.axhline(speed_threshold_high, color='r', linestyle='--', label="Порог высокой скорости")
plt.axhline(speed_threshold_low, color='g', linestyle='--', label="Порог низкой скорости")
plt.legend()
plt.title("Аномалии в скорости (высокая и низкая скорость)")
plt.xlabel("Индекс точки")
plt.ylabel("Скорость (км/ч)")
plt.show()

# Выводим информацию о точках с аномальной скоростью
print(f"Точки с высокой скоростью (> {speed_threshold_high} км/ч):")
print(high_speed_anomalies[['lat', 'lng', 'speed']])

print(f"Точки с низкой скоростью (< {speed_threshold_low} км/ч):")
print(low_speed_anomalies[['lat', 'lng', 'speed']])
