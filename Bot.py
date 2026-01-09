import requests
import time

# ضع التوكن الخاص بك هنا
TOKEN = "8361833069:AAG1q7atS-0BX4UMkt0mdAUxgjn3fz0BmhA"
URL = f"https://api.telegram.org/bot{TOKEN}/"

# دالة للحصول على الرسائل الجديدة
def get_updates(offset=None):
    url = URL + "getUpdates"
    params = {"timeout": 100, "offset": offset}
    response = requests.get(url, params=params)
    return response.json()

# دالة لإرسال رسالة
def send_message(chat_id, text):
    url = URL + "sendMessage"
    params = {"chat_id": chat_id, "text": text}
    requests.post(url, params=params)

# البوت الرئيسي
def main():
    print("✅ البوت يعمل الآن على هاتفك!")
    print("🔹 أرسل /start إلى بوتك على تلقرام")
    print("🔹 اضغط Ctrl+C لإيقاف البوت")
    
    last_update_id = None
    
    try:
        while True:
            updates = get_updates(last_update_id)
            
            if "result" in updates:
                for update in updates["result"]:
                    last_update_id = update["update_id"] + 1
                    
                    if "message" in update:
                        message = update["message"]
                        chat_id = message["chat"]["id"]
                        
                        if "text" in message:
                            text = message["text"]
                            
                            if text == "/start":
                                send_message(chat_id, "مرحباً! 👋\nأنا بوت يعمل من الهاتف!\nأرسل أي شيء وسأرد عليك.")
                            elif text == "/help":
                                send_message(chat_id, "الأوامر المتاحة:\n/start - بدء البوت\n/help - المساعدة\n/about - معلومات")
                            elif text == "/about":
                                send_message(chat_id, "هذا بوت تجريبي يعمل من الهاتف باستخدام بايثون!")
                            else:
                                send_message(chat_id, f"📩 لقد أرسلت: {text}\nجرب /help لرؤية الأوامر")
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 البوت توقف")

# تشغيل البوت
if __name__ == "__main__":
    main()
