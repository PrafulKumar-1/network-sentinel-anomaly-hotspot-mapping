import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Generate synthetic network traffic data
np.random.seed(42)
n_samples = 200

# Features: source IP, destination IP, packet size, duration
source_ips = np.random.randint(1, 255, n_samples)
destination_ips = np.random.randint(1, 255, n_samples)
packet_sizes = np.random.randint(50, 1500, n_samples)
durations = np.random.rand(n_samples) * 10  # Duration in seconds

# Introduce some anomalies (simulated attack)
n_anomalies = 20
anomaly_indices = np.random.choice(n_samples, n_anomalies, replace=False)

for i in anomaly_indices:
    source_ips[i] = np.random.randint(200, 255)  # High IP range for attackers
    packet_sizes[i] = np.random.randint(2000, 5000) # Large packets
    durations[i] = np.random.rand(1) * 0.1 # Short duration

data = pd.DataFrame({
    'source_ip': source_ips,
    'destination_ip': destination_ips,
    'packet_size': packet_sizes,
    'duration': durations
})

# Feature Scaling
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)

# Anomaly Detection using Clustering (K-Means)
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10) # explicitly set n_init
clusters = kmeans.fit_predict(scaled_data)

# Calculate anomaly scores (distance from centroid)
distances = kmeans.transform(scaled_data).min(axis=1)

# Define a threshold for anomaly detection (adjust as needed)
threshold = np.percentile(distances, 95) # Top 5% are anomalies
anomalies = distances > threshold

# Visualize the Hotspot Map
plt.figure(figsize=(10, 6))
sns.scatterplot(x='source_ip', y='destination_ip', data=data, hue=anomalies, palette={True: 'red', False: 'blue'})
plt.title('Network Traffic Anomaly Hotspot Map')
plt.xlabel('Source IP Address')
plt.ylabel('Destination IP Address')
plt.legend(title='Anomaly', loc='upper right', labels=['Normal', 'Anomaly'])
plt.show()

# Print some anomaly details
anomaly_data = data[anomalies]
print("Detected Anomalies:")
print(anomaly_data)