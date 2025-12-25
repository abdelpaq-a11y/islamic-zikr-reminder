# Without GUI
import time
import random
from datetime import datetime
from plyer import notification

# قائمة الأذكار
azkar_list = [
    "اللهم اجعلني من التوابين",
    "سبحان الله وبحمده 🌸",
    "استغفر الله العظيم 🤲",
    "لا إله إلا الله وحده لا شريك له",
    "اللهم صلِّ على محمد وآل محمد",
    "لا حول ولا قوة إلا بالله العلي العظيم",
    "حسبي الله لا إله إلا هو عليه توكلت",
    "اللهم ارحمني واغفر لي",
    "ربِّ اغفر لي وتب عليّ إنك أنت التواب الرحيم"
]

def reminder_loop(interval):
    try:
        print("✅ تم بدء التذكير العشوائي بالأذكار الإسلامية.")
        while True:
            current_time = datetime.now().strftime("%H:%M:%S")
            zekr = random.choice(azkar_list)
            print(f"[{current_time}] 📿 ذكر: {zekr}")
            notification.notify(
                title="📿 تذكير إسلامي",
                message=zekr,
                timeout=10
            )
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n⛔ تم إيقاف التذكير يدويًا. جزاك الله خيرًا 🌿")

if __name__ == "__main__":
    try:
        interval = int(input("⏱️ أدخل الفاصل الزمني بين كل ذكر (بالثواني): "))
        reminder_loop(interval)
    except ValueError:
        print("❌ برجاء إدخال رقم صحيح للفاصل الزمني.")
