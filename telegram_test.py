import requests

BOT_TOKEN = "8326382108:AAFNFpBZlfT9FjaDhf-K8gG9okpws1YOTI8"  # 🔒 thay bằng token của bạn
CHAT_ID = "5421172377"  # 🔒 thay bằng ID thật (ví dụ: 543210987)

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    response = requests.post(url, data=data)
    print("📩 Response status:", response.status_code)
    print("📩 Response body:", response.text)

# Test gửi tin nhắn
send_telegram_message("🌾 Test: Hệ thống cảnh báo AI nông nghiệp hoạt động!")
