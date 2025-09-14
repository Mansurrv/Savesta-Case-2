import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import DBSCAN
import numpy as np

data = pd.read_csv('geo_locations_astana_hackathon')
print(data.head())

coordinates = data[['lat', 'lng']].values
db = DBSCAN(eps=0.0001, min_samples=10).fit(coordinates)
data['cluster'] = db.labels_

cluster_counts = data['cluster'].value_counts()

print("Популярные маршруты (кластеры с наибольшим количеством поездок):")
print(cluster_counts)

plt.figure(figsize=(10, 6))

sns.scatterplot(x=data['lng'], y=data['lat'], hue=data['cluster'], palette="Set2", legend=None)

plt.title("Кластеры маршрутов (популярность и узкие места)")
plt.xlabel("Долгота")
plt.ylabel("Широта")
plt.show()

high_density_clusters = cluster_counts[cluster_counts > cluster_counts.quantile(0.75)]
print("Узкие места (кластер с наибольшей плотностью):")
print(high_density_clusters)

route_density = data.groupby(['latitude', 'longitude']).size()

high_density_areas = route_density[route_density > route_density.quantile(0.75)]

print("Высокая плотность поездок в этих областях:")
print(high_density_areas)
