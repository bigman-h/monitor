import time
import requests
import a2s

# --- НАСТРОЙКИ (Твои данные уже вписаны) ---
BOT_TOKEN = "8604091607:AAEOqSKoTcfmQQe9fAig83VG3qJY8LHWG40"
CHAT_IDS = ["5668264711", "7660693016"]
IP = "45.11.16.73"
PORT = 7027

# Список игроков для отслеживания
TARGETS = {
    "Макс Марцинкевич": [False, 0],
    "Tranquilizator": [False, 0],
    "Flutty": [False, 0]
}

def send_tg_to_all(text):
    """Функция рассылки уведомлений всем в списке CHAT_IDS"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    for chat_id in CHAT_IDS:
        try:
            payload = {
                "chat_id": chat_id, 
                "text": text, 
                "parse_mode": "Markdown"
            }
            requests.post(url, json=payload, timeout=10)
        except Exception as e:
            print(f"Ошибка отправки в TG: {e}")

print("🚀 Бот-мониторинг запущен в облаке!")

while True:
    try:
        # Опрашиваем сервер Garry's Mod
        players = a2s.players((IP, PORT), timeout=15)
        online_names = [p.name.lower() for p in players]
        
        for name in TARGETS:
            # Проверяем, есть ли имя игрока в списке онлайна
            is_now_here = any(name.lower() in p_name for p_name in online_names)
            
            # Если игрок только что зашел
            if is_now_here and not TARGETS[name][0]:
                TARGETS[name][0] = True
                TARGETS[name][1] = time.time()
                send_tg_to_all(f"🎯 *{name}* зашел на сервер!")
                print(f"[{time.strftime('%H:%M:%S')}] {name} зашел")
                
            # Если игрок вышел
            elif not is_now_here and TARGETS[name][0]:
                duration = int((time.time() - TARGETS[name][1]) / 60)
                send_tg_to_all(f"❌ *{name}* вышел. Был в сети: {duration} мин.")
                TARGETS[name][0] = False
                print(f"[{time.strftime('%H:%M:%S')}] {name} вышел")

    except Exception as e:
        # Если сервер лег или лагает, бот просто ждет и не вылетает
        print(f"Ошибка связи с сервером: {e}")
        pass

    # Интервал проверки — 30 секунд
    time.sleep(30)
          
