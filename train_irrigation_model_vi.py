import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
import joblib
import warnings
warnings.filterwarnings("ignore")

print("💧 Bắt đầu huấn luyện mô hình GỢI Ý TƯỚI TIÊU (phiên bản tiếng Việt)")

# === 1️⃣ Đọc dữ liệu ===
df = pd.read_csv("irrigation_data_vi.csv").dropna()
print(f"✅ Dữ liệu đã nạp: {df.shape[0]} dòng, {df.shape[1]} cột")

print("📋 Các cột:", list(df.columns))
print(df.head(3))

# === 2️⃣ Tạo đặc trưng mở rộng (Feature Engineering) ===
if all(col in df.columns for col in ["nhiet_do", "do_am_khong_khi"]):
    df["ti_le_nhiet_am"] = df["nhiet_do"] / (df["do_am_khong_khi"] + 1)

if all(col in df.columns for col in ["luong_mua", "gio_nang"]):
    df["ti_le_mua_nang"] = df["luong_mua"] / (df["gio_nang"] + 1)

if all(col in df.columns for col in ["do_am_dat", "luong_mua"]):
    df["chi_so_thieu_nuoc"] = df["do_am_dat"] - (df["luong_mua"] / 100)

# === 3️⃣ Tách dữ liệu ===
target = "loai_tuoi"
X = df.drop(columns=[target])
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# === 4️⃣ Phân loại cột số & cột phân loại ===
num_features = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
cat_features = X.select_dtypes(include=["object"]).columns.tolist()

# === 5️⃣ Tiền xử lý ===
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), num_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features)
    ]
)

# === 6️⃣ Tạo pipeline SMOTE + mô hình ===
model = GradientBoostingClassifier(random_state=42)

pipeline = ImbPipeline(steps=[
    ("preprocess", preprocessor),
    ("smote", SMOTE(random_state=42)),
    ("model", model)
])

# === 7️⃣ Tập tham số thử nghiệm (rút gọn để chạy nhanh) ===
param_grid = {
    "model__n_estimators": [100, 200],
    "model__learning_rate": [0.05, 0.1],
    "model__max_depth": [2, 3]
}

print("🚀 Đang huấn luyện mô hình... (quá trình có thể mất 1–2 phút)")
grid = GridSearchCV(
    pipeline,
    param_grid,
    cv=3,
    scoring="f1_weighted",
    n_jobs=-1,
    verbose=2
)

# === 8️⃣ Huấn luyện ===
grid.fit(X_train, y_train)

# === 9️⃣ Đánh giá mô hình ===
y_pred = grid.predict(X_test)
acc = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average="weighted")

print("\n✅ Tham số tốt nhất:", grid.best_params_)
print(f"📊 Độ chính xác (Accuracy): {acc:.3f}")
print(f"🎯 F1-score: {f1:.3f}\n")
print("🔍 Báo cáo chi tiết:")
print(classification_report(y_test, y_pred))

# === 🔟 Lưu mô hình ===
joblib.dump(grid.best_estimator_, "irrigation_model_vi.pkl")
print("\n💾 Đã lưu mô hình: irrigation_model_vi.pkl")
print("🎉 Huấn luyện mô hình tiếng Việt cho tưới tiêu hoàn tất!")
