import pandas as pd

print("🌿 Đang dịch nhãn sang tiếng Việt và ghi đè lên các file dataset...")

# === 1️⃣ Dataset: Sâu bệnh ===
try:
    df_disease = pd.read_csv("crop_disease_data_vi.csv")
    if "tinh_trang_sau_benh" in df_disease.columns:
        map_disease = {
            "Mild": "Nhẹ",
            "Moderate": "Trung bình",
            "Severe": "Nặng"
        }
        df_disease["tinh_trang_sau_benh"] = df_disease["tinh_trang_sau_benh"].replace(map_disease)
        df_disease.to_csv("crop_disease_data_vi.csv", index=False)
        print("✅ Đã dịch nhãn 'tinh_trang_sau_benh' trong crop_disease_data_vi.csv")
    else:
        print("⚠️ Không tìm thấy cột 'tinh_trang_sau_benh' trong crop_disease_data_vi.csv")
except Exception as e:
    print("❌ Lỗi khi xử lý crop_disease_data_vi.csv:", e)

# === 2️⃣ Dataset: Tưới tiêu ===
try:
    df_irrigation = pd.read_csv("irrigation_data_vi.csv")
    if "loai_tuoi" in df_irrigation.columns:
        map_irrigation = {
            "Sprinkler": "Phun",
            "Drip": "Nhỏ giọt",
            "Manual": "Thủ công"
        }
        df_irrigation["loai_tuoi"] = df_irrigation["loai_tuoi"].replace(map_irrigation)
        df_irrigation.to_csv("irrigation_data_vi.csv", index=False)
        print("✅ Đã dịch nhãn 'loai_tuoi' trong irrigation_data_vi.csv")
    else:
        print("⚠️ Không tìm thấy cột 'loai_tuoi' trong irrigation_data_vi.csv")
except Exception as e:
    print("❌ Lỗi khi xử lý irrigation_data_vi.csv:", e)

# === 3️⃣ Dataset: Bón phân ===
try:
    df_fertilizer = pd.read_csv("fertilizer_data_vi.csv")
    if "loai_phan_bon" in df_fertilizer.columns:
        map_fertilizer = {
            "Organic": "Hữu cơ",
            "Inorganic": "Vô cơ",
            "Mixed": "Hỗn hợp"
        }
        df_fertilizer["loai_phan_bon"] = df_fertilizer["loai_phan_bon"].replace(map_fertilizer)
        df_fertilizer.to_csv("fertilizer_data_vi.csv", index=False)
        print("✅ Đã dịch nhãn 'loai_phan_bon' trong fertilizer_data_vi.csv")
    else:
        print("⚠️ Không tìm thấy cột 'loai_phan_bon' trong fertilizer_data_vi.csv")
except Exception as e:
    print("❌ Lỗi khi xử lý fertilizer_data_vi.csv:", e)

print("\n🎯 Hoàn tất! Tất cả nhãn đã được dịch sang tiếng Việt và ghi đè thành công.")
