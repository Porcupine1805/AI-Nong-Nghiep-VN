import pandas as pd
import os

# Đường dẫn tới dataset gốc
DATA_PATH = os.path.expanduser("~/smart_farming_data/Smart_Farming_Crop_Yield_2024.csv")

# Đọc dữ liệu
df = pd.read_csv(DATA_PATH)

print("✅ Dataset loaded:", df.shape, "records")

# ====== 1. DỮ LIỆU DỰ ĐOÁN SÂU BỆNH ======
disease_cols = [
    "region", "crop_type", "soil_moisture_%", "soil_pH",
    "temperature_C", "humidity_%", "rainfall_mm", "sunlight_hours",
    "NDVI_index", "latitude", "longitude", "crop_disease_status"
]
disease_df = df[disease_cols].dropna()
disease_df.to_csv("crop_disease_data.csv", index=False)
print("🌾 Saved crop_disease_data.csv:", disease_df.shape)

# ====== 2. DỮ LIỆU GỢI Ý TƯỚI TIÊU ======
irrigation_cols = [
    "region", "crop_type", "soil_moisture_%", "temperature_C",
    "humidity_%", "rainfall_mm", "sunlight_hours", "total_days", "irrigation_type"
]
irrigation_df = df[irrigation_cols].dropna()
irrigation_df.to_csv("irrigation_data.csv", index=False)
print("💧 Saved irrigation_data.csv:", irrigation_df.shape)

# ====== 3. DỮ LIỆU GỢI Ý BÓN PHÂN ======
fertilizer_cols = [
    "region", "crop_type", "soil_pH", "soil_moisture_%",
    "temperature_C", "rainfall_mm", "sunlight_hours",
    "NDVI_index", "yield_kg_per_hectare", "fertilizer_type"
]
fertilizer_df = df[fertilizer_cols].dropna()
fertilizer_df.to_csv("fertilizer_data.csv", index=False)
print("🌱 Saved fertilizer_data.csv:", fertilizer_df.shape)

print("\n🎯 All filtered datasets saved successfully!")
