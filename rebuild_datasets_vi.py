import pandas as pd

print("🌾 Bắt đầu tái tạo và Việt hóa 3 bộ dataset...")

# === 1️⃣ Bộ dữ liệu DỰ ĐOÁN SÂU BỆNH ===
df_disease = pd.read_csv("crop_disease_data.csv")

# Giữ lại các cột cần thiết
keep_cols = [
    "crop_type", "soil_moisture_%", "soil_pH", "temperature_C",
    "humidity_%", "rainfall_mm", "sunlight_hours", "NDVI_index", "crop_disease_status"
]
df_disease = df_disease[keep_cols]

# Đổi tên sang tiếng Việt
df_disease = df_disease.rename(columns={
    "crop_type": "loai_cay_trong",
    "soil_moisture_%": "do_am_dat",
    "soil_pH": "do_pH_dat",
    "temperature_C": "nhiet_do",
    "humidity_%": "do_am_khong_khi",
    "rainfall_mm": "luong_mua",
    "sunlight_hours": "gio_nang",
    "NDVI_index": "chi_so_NDVI",
    "crop_disease_status": "tinh_trang_sau_benh"
})

df_disease.to_csv("crop_disease_data_vi.csv", index=False)
print("✅ Đã tạo: crop_disease_data_vi.csv")

# === 2️⃣ Bộ dữ liệu GỢI Ý TƯỚI TIÊU ===
df_irrigation = pd.read_csv("irrigation_data.csv")

keep_cols = [
    "crop_type", "soil_moisture_%", "temperature_C", "humidity_%",
    "rainfall_mm", "sunlight_hours", "total_days", "irrigation_type"
]
df_irrigation = df_irrigation[keep_cols]

df_irrigation = df_irrigation.rename(columns={
    "crop_type": "loai_cay_trong",
    "soil_moisture_%": "do_am_dat",
    "temperature_C": "nhiet_do",
    "humidity_%": "do_am_khong_khi",
    "rainfall_mm": "luong_mua",
    "sunlight_hours": "gio_nang",
    "total_days": "so_ngay_canh_tac",
    "irrigation_type": "loai_tuoi"
})

df_irrigation.to_csv("irrigation_data_vi.csv", index=False)
print("✅ Đã tạo: irrigation_data_vi.csv")

# === 3️⃣ Bộ dữ liệu GỢI Ý BÓN PHÂN ===
df_fertilizer = pd.read_csv("fertilizer_data.csv")

keep_cols = [
    "crop_type", "soil_pH", "soil_moisture_%", "temperature_C",
    "rainfall_mm", "sunlight_hours", "NDVI_index", "fertilizer_type"
]
df_fertilizer = df_fertilizer[keep_cols]

df_fertilizer = df_fertilizer.rename(columns={
    "crop_type": "loai_cay_trong",
    "soil_pH": "do_pH_dat",
    "soil_moisture_%": "do_am_dat",
    "temperature_C": "nhiet_do",
    "rainfall_mm": "luong_mua",
    "sunlight_hours": "gio_nang",
    "NDVI_index": "chi_so_NDVI",
    "fertilizer_type": "loai_phan_bon"
})

df_fertilizer.to_csv("fertilizer_data_vi.csv", index=False)
print("✅ Đã tạo: fertilizer_data_vi.csv")

print("\n🎉 Hoàn tất! Cả 3 dataset Việt hóa đã được lưu thành công:")
print(" ├─ crop_disease_data_vi.csv")
print(" ├─ irrigation_data_vi.csv")
print(" └─ fertilizer_data_vi.csv")

