import json
import time
import os
import uuid
from pynput import keyboard, mouse

class FlowStateCore:
    def __init__(self):
        # Her çalışma için benzersiz bir session_id oluşturur
        self.session_id = str(uuid.uuid4())[:8]
        self.log_file = "flowstate_data.json"
        self._prepare_file()

    def _prepare_file(self):
        """JSON dosyasının varlığını ve formatını kontrol eder."""
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                json.dump([], f)

    def write_to_json(self, event_type, value, extra_data=None):
        """Tüm event'leri sadeleştirilmiş tek bir formatta toplar."""
        entry = {
            "session_id": self.session_id,
            "event_type": event_type,
            "value": value,
            "timestamp": time.time()
        }
        if extra_data:
            entry.update(extra_data)

        # Uzun süreli çalışmada bellek hatası almamak için dosyayı aç-kapat yapar.
        try:
            with open(self.log_file, 'r+') as f:
                data = json.load(f)
                data.append(entry)
                f.seek(0)
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Kritik Hata: {e}")

    # --- Sadeleştirilmiş Event Yakalayıcılar ---
    def on_press(self, key):
        val = key.char if hasattr(key, 'char') else str(key)
        self.write_to_json("keyboard", val)

    def on_click(self, x, y, button, pressed):
        if pressed:
            self.write_to_json("mouse_click", str(button), {"x": x, "y": y})

    def run(self):
        print(f"--- Session Başladı: {self.session_id} ---")
        print("Test başladı: Yoğun kullanımda crash testi devrededir.")
        
        with keyboard.Listener(on_press=self.on_press) as k_listener, \
             mouse.Listener(on_click=self.on_click) as m_listener:
            try:
                k_listener.join()
                m_listener.join()
            except KeyboardInterrupt:
                print(f"\nSession {self.session_id} başarıyla sonlandırıldı.")

if __name__ == "__main__":
    core = FlowStateCore()
    core.run()