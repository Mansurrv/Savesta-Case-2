import pandas as pd
import numpy as np

data = pd.read_csv('geo_locations_astana_hackathon')
data['timestamp'] = pd.date_range(start='2025-01-01', periods=len(data), freq='T')

print(data.head())
