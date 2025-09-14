import pandas as pd
import folium
from folium.plugins import HeatMap

file_path = "geo_locations_astana_hackathon"
df = pd.read_csv(file_path)

df = df.rename(columns={'randomized_id': 'trip_id'})

df["delta_spd"] = df.groupby("trip_id")["spd"].diff().abs()
df["delta_azm"] = df.groupby("trip_id")["azm"].diff().abs()
df["delta_azm"] = df["delta_azm"].apply(lambda x: min(x, 360 - x) if pd.notnull(x) else x)
anomalies = df[
    (df["delta_spd"] > 10) |
    (df["delta_azm"] > 45)
]

center = [df["lat"].mean(), df["lng"].mean()]
m = folium.Map(location=center, zoom_start=13)

HeatMap(
    df[["lat", "lng"]].dropna().values.tolist(),
    radius=8,
    blur=12,
    max_zoom=1
).add_to(m)

for _, row in anomalies.head(1000).iterrows():
    folium.CircleMarker(
        location=[row["lat"], row["lng"]],
        radius=5,
        color="red",
        fill=True,
        fill_opacity=0.9,
        popup=f"Trip: {row['trip_id']} | Δspd: {row['delta_spd']:.2f} | Δazm: {row['delta_azm']:.2f}"
    ).add_to(m)

m.save("anomalies_map.html")
print("(аномалии ограничены до 1000 точек)")