import streamlit as st
import pandas as pd
import joblib
import random
import time
import requests
import json
from datetime import datetime

BOT_TOKEN = "8326382108:AAFNFpBZlfT9FjaDhf-K8gG9okpws1YOTI8"
CHAT_ID = "5421172377"

def send_telegram_message(message: str):
    """Gửi tin nhắn Telegram cảnh báo"""
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        data = {"chat_id": CHAT_ID, "text": message}
        requests.post(url, data=data)
        print("✅ Đã gửi cảnh báo Telegram:", message)
    except Exception as e:
        print("⚠️ Không thể gửi cảnh báo Telegram:", e)

st.set_page_config(page_title="Trợ lý Nông nghiệp Việt Nam 🌾", layout="wide", page_icon="🌱")

st.title("🤖 Trợ lý Nông nghiệp Việt Nam – Mô phỏng Cảm biến & Dự đoán")

# ====== Load model ======
@st.cache_resource
def load_models():
    disease_model = joblib.load("disease_model_vi.pkl")
    irrigation_model = joblib.load("irrigation_model_vi.pkl")
    fertilizer_model = joblib.load("fertilizer_model_vi.pkl")
    return disease_model, irrigation_model, fertilizer_model

disease_model, irrigation_model, fertilizer_model = load_models()
st.sidebar.success("✅ Mô hình đã sẵn sàng!")

# ====== Chế độ hoạt động ======
mode = st.sidebar.radio(
    "🔧 Chọn chế độ hoạt động:",
    ["✏️ Nhập thủ công", "🌡️ Mô phỏng cảm biến thời gian thực"]
)

loai_cay = st.sidebar.selectbox("Loại cây trồng", ["Lúa", "Ngô", "Đậu nành", "Bông", "Lúa mì"])

# ====== 1️⃣ Nếu chế độ thủ công ======
if mode == "✏️ Nhập thủ công":
    do_am_dat = st.sidebar.slider("Độ ẩm đất (%)", 0, 100, 55)
    do_pH_dat = st.sidebar.slider("Độ pH đất", 4.0, 9.0, 6.5)
    nhiet_do = st.sidebar.slider("Nhiệt độ (°C)", 10, 45, 30)
    do_am_khong_khi = st.sidebar.slider("Độ ẩm không khí (%)", 0, 100, 70)
    luong_mua = st.sidebar.slider("Lượng mưa (mm)", 0, 500, 120)
    gio_nang = st.sidebar.slider("Giờ nắng/ngày", 0, 15, 8)
    chi_so_NDVI = st.sidebar.slider("Chỉ số NDVI (0.3–0.9)", 0.3, 0.9, 0.7)
    so_ngay_canh_tac = st.sidebar.slider("Số ngày canh tác", 30, 200, 100)

# ====== 2️⃣ Nếu chế độ mô phỏng cảm biến ======
else:
    st.sidebar.info("🌡️ Dữ liệu cảm biến được cập nhật tự nhiên mỗi 5 giây.")
    
    # --- Khởi tạo session_state nếu chưa có ---
    if "sensors" not in st.session_state:
        st.session_state.sensors = {
            "do_am_dat": random.uniform(40, 70),
            "do_pH_dat": random.uniform(5.8, 7.0),
            "nhiet_do": random.uniform(25, 33),
            "do_am_khong_khi": random.uniform(50, 80),
            "luong_mua": random.uniform(0, 150),
            "gio_nang": random.uniform(5, 10),
            "chi_so_NDVI": random.uniform(0.4, 0.8),
            "so_ngay_canh_tac": random.randint(60, 120)
        }

    # --- Hàm cập nhật nhẹ mỗi lần ---
    def smooth_update(val, minv, maxv, step=0.03):
        change = val * (1 + random.uniform(-step, step))
        return max(min(change, maxv), minv)

    sensors = st.session_state.sensors
    sensors["do_am_dat"] = smooth_update(sensors["do_am_dat"], 30, 80)
    sensors["do_pH_dat"] = smooth_update(sensors["do_pH_dat"], 5.5, 7.5)
    sensors["nhiet_do"] = smooth_update(sensors["nhiet_do"], 20, 38)
    sensors["do_am_khong_khi"] = smooth_update(sensors["do_am_khong_khi"], 40, 90)
    sensors["luong_mua"] = smooth_update(sensors["luong_mua"], 0, 200)
    sensors["gio_nang"] = smooth_update(sensors["gio_nang"], 4, 12)
    sensors["chi_so_NDVI"] = smooth_update(sensors["chi_so_NDVI"], 0.4, 0.85)

    # --- Gán biến ---
    do_am_dat = sensors["do_am_dat"]
    do_pH_dat = sensors["do_pH_dat"]
    nhiet_do = sensors["nhiet_do"]
    do_am_khong_khi = sensors["do_am_khong_khi"]
    luong_mua = sensors["luong_mua"]
    gio_nang = sensors["gio_nang"]
    chi_so_NDVI = sensors["chi_so_NDVI"]
    so_ngay_canh_tac = sensors["so_ngay_canh_tac"]

# ====== Chuẩn bị dữ liệu ======
df = pd.DataFrame([{
    "loai_cay_trong": loai_cay,
    "do_am_dat": do_am_dat,
    "do_pH_dat": do_pH_dat,
    "nhiet_do": nhiet_do,
    "do_am_khong_khi": do_am_khong_khi,
    "luong_mua": luong_mua,
    "gio_nang": gio_nang,
    "chi_so_NDVI": chi_so_NDVI,
    "so_ngay_canh_tac": so_ngay_canh_tac
}])

# ====== Feature Engineering ======
df["ti_le_nhiet_am"] = df["nhiet_do"] / (df["do_am_khong_khi"] + 1)
df["ti_le_mua_nang"] = df["luong_mua"] / (df["gio_nang"] + 1)
df["chi_so_thieu_nuoc"] = df["do_am_dat"] - (df["luong_mua"] / 100)
df["tuong_tac_pH_nhiet"] = df["do_pH_dat"] * df["nhiet_do"]
df["mat_chat_dinh_duong"] = df["luong_mua"] * (1 - df["do_am_dat"] / 100)
df["chi_so_phat_trien"] = df["chi_so_NDVI"] * df["gio_nang"]

# ====== Dự đoán ======

benh = disease_model.predict(df)[0]
tuoi = irrigation_model.predict(df)[0]
phan = fertilizer_model.predict(df)[0]

# === Lưu kết quả dự đoán mới nhất ===
last_result = {
    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "benh": str(benh),
    "tuoi": str(tuoi),
    "phan": str(phan),
    "nhiet_do": float(df["nhiet_do"].iloc[0]),
    "do_am_dat": float(df["do_am_dat"].iloc[0]),
    "do_am_khong_khi": float(df["do_am_khong_khi"].iloc[0]),
    "luong_mua": float(df["luong_mua"].iloc[0]),
    "gio_nang": float(df["gio_nang"].iloc[0]),
    "chi_so_NDVI": float(df["chi_so_NDVI"].iloc[0])
}

with open("last_prediction.json", "w", encoding="utf-8") as f:
    json.dump(last_result, f, ensure_ascii=False, indent=4, default=str)


# === Kiểm tra và gửi cảnh báo Telegram ===
if benh == "Nặng":
    send_telegram_message("⚠️ Cảnh báo: Cây trồng đang bị bệnh NẶNG! Cần xử lý ngay 🌾")
if tuoi == "Tưới bằng tay":
    send_telegram_message("💧 Cảnh báo: Cần tưới thủ công, độ ẩm đất đang thấp!")


# ====== Hiển thị ======
benh_icon = {"Nhẹ": "🟢", "Trung bình": "🟠", "Nặng": "🔴"}.get(benh, "⚪")
benh_color = {"Nhẹ": "#4CAF50", "Trung bình": "#FFC107", "Nặng": "#E53935"}.get(benh, "#9E9E9E")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"<h3 style='color:{benh_color};'>🌾 Sâu bệnh</h3>", unsafe_allow_html=True)
    st.markdown(f"<h2 style='color:{benh_color};'>{benh_icon} {benh}</h2>", unsafe_allow_html=True)
with col2:
    st.markdown("<h3>💧 Tưới tiêu</h3>", unsafe_allow_html=True)
    st.markdown(f"<h2>💦 {tuoi}</h2>", unsafe_allow_html=True)
with col3:
    st.markdown("<h3>🌱 Phân bón</h3>", unsafe_allow_html=True)
    st.markdown(f"<h2>🌿 {phan}</h2>", unsafe_allow_html=True)

if benh == "Nặng":
    st.error("⚠️ Cảnh báo: Cây trồng đang bị **bệnh nặng**, cần kiểm tra và xử lý sớm!")

# ====== Biểu đồ & dữ liệu ======
st.markdown("---")
st.write("### 🌤️ Dữ liệu môi trường hiện tại")
st.dataframe(df, width="stretch")
chart_data = df[["nhiet_do", "do_am_dat", "do_am_khong_khi", "luong_mua", "gio_nang", "chi_so_NDVI"]].T
chart_data.columns = ["Giá trị"]
st.bar_chart(chart_data)

# ====== Cập nhật lại nếu mô phỏng ======
if mode == "🌡️ Mô phỏng cảm biến thời gian thực":
    time.sleep(5)
    st.rerun()
