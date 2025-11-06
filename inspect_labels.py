import pandas as pd

print("🔍 Đang đọc các nhãn (label) thực tế trong 3 dataset...\n")

# === 1️⃣ Sâu bệnh ===
try:
    df_disease = pd.read_csv("crop_disease_data_vi.csv")
    if "tinh_trang_sau_benh" in df_disease.columns:
        print("🌾 crop_disease_data_vi.csv — cột 'tinh_trang_sau_benh':")
        print(df_disease["tinh_trang_sau_benh"].unique(), "\n")
    else:
        print("⚠️ Không tìm thấy cột 'tinh_trang_sau_benh' trong crop_disease_data_vi.csv\n")
except Exception as e:
    print("❌ Lỗi đọc crop_disease_data_vi.csv:", e)

# === 2️⃣ Tưới tiêu ===
try:
    df_irrigation = pd.read_csv("irrigation_data_vi.csv")
    if "loai_tuoi" in df_irrigation.columns:
        print("💧 irrigation_data_vi.csv — cột 'loai_tuoi':")
        print(df_irrigation["loai_tuoi"].unique(), "\n")
    else:
        print("⚠️ Không tìm thấy cột 'loai_tuoi' trong irrigation_data_vi.csv\n")
except Exception as e:
    print("❌ Lỗi đọc irrigation_data_vi.csv:", e)

# === 3️⃣ Bón phân ===
try:
    df_fertilizer = pd.read_csv("fertilizer_data_vi.csv")
    if "loai_phan_bon" in df_fertilizer.columns:
        print("🌱 fertilizer_data_vi.csv — cột 'loai_phan_bon':")
        print(df_fertilizer["loai_phan_bon"].unique(), "\n")
    else:
        print("⚠️ Không tìm thấy cột 'loai_phan_bon' trong fertilizer_data_vi.csv\n")
except Exception as e:
    print("❌ Lỗi đọc fertilizer_data_vi.csv:", e)
