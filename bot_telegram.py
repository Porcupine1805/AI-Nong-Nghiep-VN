from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
import datetime
import json
import os
import pandas as pd
import csv

# === Cấu hình Bot ===
BOT_TOKEN = "8326382108:AAFNFpBZlfT9FjaDhf-K8gG9okpws1YOTI8"     # ⚠️ thay bằng token thật
ADMIN_ID = 5421172377                  # ⚠️ thay bằng chat_id của bạn

# === Hàm trợ giúp ===
def get_status_text():
    now = datetime.datetime.now().strftime("%H:%M %d/%m/%Y")

    if not os.path.exists("last_prediction.json"):
        return (
            "⚠️ Chưa có dữ liệu dự đoán mới.\n"
            "Vui lòng chạy dashboard AI trước khi yêu cầu trạng thái."
        )

    with open("last_prediction.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    text = (
        f"🛰️ **Trạng thái ruộng hiện tại**\n"
        f"⏰ Cập nhật: {data.get('timestamp', now)}\n\n"
        f"🌡️ Nhiệt độ: {data.get('nhiet_do', '?')}°C\n"
        f"💧 Độ ẩm đất: {data.get('do_am_dat', '?')}%\n"
        f"☁️ Độ ẩm không khí: {data.get('do_am_khong_khi', '?')}%\n"
        f"🌧️ Lượng mưa: {data.get('luong_mua', '?')} mm\n"
        f"🌞 Giờ nắng TB: {data.get('gio_nang', '?')}h\n"
        f"🌱 NDVI: {data.get('chi_so_NDVI', '?')}\n\n"
        f"📊 **Dự đoán AI:**\n"
        f"🌾 Sâu bệnh: *{data.get('benh', '?')}*\n"
        f"💧 Tưới tiêu: *{data.get('tuoi', '?')}*\n"
        f"🌿 Phân bón: *{data.get('phan', '?')}*\n"
    )
    return text

def get_alerts_text():
    path = "alerts_log.csv"

    if not os.path.exists(path):
        return "✅ Hiện không có cảnh báo nào gần đây!"

    alerts = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        alerts = list(reader)[-3:]  # lấy 3 dòng gần nhất (nếu có)

    if not alerts:
        return "✅ Hiện không có cảnh báo nào gần đây!"

    text = "🚨 **Cảnh báo gần đây:**\n"
    for time, message in alerts:
        text += f"🕓 {time} - {message}\n"

    return text

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛰️ Trạng thái ruộng", callback_data="status")],
        [InlineKeyboardButton("🚨 Cảnh báo gần đây", callback_data="alerts")],
        [InlineKeyboardButton("🤖 Tư vấn nhanh", callback_data="advice")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Chọn chức năng bạn muốn sử dụng:", reply_markup=reply_markup)

# === Xử lý khi nhấn nút ===
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "status":
        await query.message.reply_markdown(get_status_text())

    elif query.data == "alerts":
        await query.message.reply_markdown(get_alerts_text())

    elif query.data == "advice":
        await query.message.reply_text(
            "💬 Gửi câu hỏi của bạn về cây trồng (ví dụ: 'Lúa bị vàng lá, nên làm gì?'), "
            "tôi sẽ gợi ý biện pháp xử lý phù hợp 🌾"
        )

# === Tư vấn tự nhiên (giả lập) ===
async def advice_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "tưới" in text or "ẩm" in text:
        reply = "💧 Nên tưới nhỏ giọt trong 1–2 giờ để giữ ẩm đất ở mức 60–65%."
    elif "bệnh" in text or "lá" in text:
        reply = "🌾 Có thể cây đang bị bệnh đạo ôn nhẹ, nên kiểm tra lá non và phun thuốc sinh học sớm."
    elif "phân" in text:
        reply = "🌱 Khuyến nghị sử dụng phân hữu cơ trộn kali để kích thích ra hoa."
    else:
        reply = "🤖 Tôi chưa hiểu rõ câu hỏi, bạn có thể nói cụ thể hơn về cây hoặc triệu chứng không?"
    await update.message.reply_text(reply)

# === Lệnh /start hoặc /help ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await help_command(update, context)

# === Main ===
if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, advice_response))

    print("🌾 Bot đang hoạt động... Nhấn Ctrl+C để dừng.")
    app.run_polling()
