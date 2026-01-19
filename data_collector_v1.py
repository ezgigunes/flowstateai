import json
import time
import os
from pynput import keyboard, mouse

# 1. Dosya Hazırlığı: Verileri nereye kaydedeceğiz?
KEYBOARD_FILE = "keyboard.json"
MOUSE_FILE = "mouse.json"

# Dosyalar yoksa boş bir liste olarak oluştur (Hata almamak için)
for file in [KEYBOARD_FILE, MOUSE_FILE]:
    if not os.path.exists(file):
        with open(file, 'w') as f:
            json.dump([], f)

# 2. Veriyi Dosyaya Yazma Fonksiyonu
def save_data(filename, new_entry):
    try:
        # Mevcut veriyi oku
        with open(filename, 'r') as f:
            data = json.load(f)
        
        # Yeni veriyi listeye ekle
        data.append(new_entry)
        
        # Dosyayı güncelle
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Hata oluştu: {e}")

# --- DİNLEYİCİLER ---

def on_press(key):
    try: k = key.char
    except AttributeError: k = str(key)
    
    entry = {"event": "key_press", "key": k, "time": time.time()}
    print(f"Klavye Kaydedildi: {k}")
    save_data(KEYBOARD_FILE, entry)

def on_click(x, y, button, pressed):
    if pressed:
        entry = {"event": "mouse_click", "button": str(button), "x": x, "y": y, "time": time.time()}
        print(f"Mouse Tık Kaydedildi: {button}")
        save_data(MOUSE_FILE, entry)

# Dinleyicileri Başlat
k_listener = keyboard.Listener(on_press=on_press)
m_listener = mouse.Listener(on_click=on_click)

k_listener.start()
m_listener.start()

print("FlowStateAI: Veriler JSON dosyalarına kaydediliyor... (Ctrl+C ile durdur)")
k_listener.join()
m_listener.join()



