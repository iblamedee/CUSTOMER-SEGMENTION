import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

# Load data
def load_data(path):
    return pd.read_csv(path)

# Preprocess data
def preprocess_data(df):
    features = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]
    
    imputer = SimpleImputer(strategy='median')
    features = imputer.fit_transform(features)


    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(features)
    
    return scaled_data, scaler

# Train KMeans
def train_kmeans(data, k=5):
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(data)
    return kmeans, labels