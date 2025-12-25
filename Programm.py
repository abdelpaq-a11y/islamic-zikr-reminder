# Programm
import time
import threading
import random
from tkinter import *
from datetime import datetime
from plyer import notification
running = False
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
def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    time_label.config(text=f"🕒 الوقت الآن: {current_time}")
    root.after(1000, update_time)
def start_reminder():
    global running
    try:
        interval = int(interval_entry.get())
    except ValueError:
        status_label.config(text="❌ أدخل رقمًا صحيحًا للفاصل", fg="red")
        return
    status_label.config(text="✅ التذكير شغّال بأذكار عشوائية", fg="white")
    running = True
    threading.Thread(target=reminder_loop, args=(interval,), daemon=True).start()
def stop_reminder():
    global running
    running = False
    status_label.config(text="⛔ تم إيقاف التذكير", fg="orange")
def reminder_loop(interval):
    global running
    while running:
        zekr = random.choice(azkar_list)
        message_entry.delete(0, END)
        message_entry.insert(0, zekr)
        notification.notify(
            title="📿 تذكير إسلامي",
            message=zekr,
            timeout=10
        )
        time.sleep(interval)
root = Tk()
root.title("🕌 التذكير الإسلامي العشوائي")
root.geometry("500x460")
root.configure(bg="#064e3b")
frame = Frame(root, bg="#065f46", bd=3, relief=RIDGE)
frame.place(relx=0.05, rely=0.05, relwidth=0.9, relheight=0.9)
Label(frame, text="﴿ وَذَكِّرْ فَإِنَّ الذِّكْرَى تَنفَعُ الْمُؤْمِنِينَ ﴾", 
      font=("Cairo", 13, "bold"), fg="#facc15", bg="#065f46").pack(pady=10)
time_label = Label(frame, font=("Cairo", 11), bg="#065f46", fg="#f8fafc")
time_label.pack()
update_time()
Label(frame, text="🕋 الذكر الحالي:", font=("Cairo", 11), bg="#065f46", fg="white").pack()
message_entry = Entry(frame, font=("Arial", 12), justify=RIGHT, width=40)
message_entry.pack(pady=5)
Label(frame, text="⏱️ الفاصل الزمني بين كل ذكر (بالثواني):", font=("Cairo", 11), bg="#065f46", fg="white").pack()
interval_entry = Entry(frame, font=("Arial", 12), justify=CENTER, width=10)
interval_entry.insert(0, "10")
interval_entry.pack(pady=5)
btn_frame = Frame(frame, bg="#065f46")
btn_frame.pack(pady=15)
Button(btn_frame, text="🚀 ابدأ التذكير", font=("Cairo", 11, "bold"), bg="#15803d", fg="white", command=start_reminder, width=15).pack(side=LEFT, padx=10)
Button(btn_frame, text="🛑 إيقاف التذكير", font=("Cairo", 11, "bold"), bg="#dc2626", fg="white", command=stop_reminder, width=15).pack(side=LEFT, padx=10)
status_label = Label(frame, text="", font=("Cairo", 11), bg="#065f46", fg="white")
status_label.pack()
root.mainloop()
