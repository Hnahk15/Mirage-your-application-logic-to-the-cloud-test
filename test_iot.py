import paho.mqtt.client as mqtt
import time
import random
import json

# --- CẤU HÌNH ---
THINGSBOARD_HOST = 'mqtt.thingsboard.cloud'
ACCESS_TOKEN = 'oJWx0j4RNMNPmOI547eF' 
TOPIC = 'v1/devices/me/telemetry'

# Dùng Version 2 mới nhất
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(ACCESS_TOKEN)

def on_connect(client, userdata, flags, reasonCode, properties):
    if reasonCode == 0:
        print("✅ KẾT NỐI THÀNH CÔNG!")
    else:
        print(f"❌ LỖI KẾT NỐI: {reasonCode}")

client.on_connect = on_connect

try:
    client.connect(THINGSBOARD_HOST, 1883, 60)
    client.loop_start() # Bắt đầu luồng gửi dữ liệu ngầm

    print("--- Đang gửi dữ liệu liên tục mỗi 5 giây. Nhấn Ctrl+C để dừng ---")
    
    while True:
        moisture_val = round(random.uniform(20.0, 80.0), 2)
        # Ép kiểu dữ liệu thành chuỗi JSON chuẩn
        payload = json.dumps({"temperature": moisture_val})
        
        result = client.publish(TOPIC, payload, qos=1)
        
        # Chờ gói tin được gửi đi hoàn toàn
        result.wait_for_publish() 
        
        if result.is_published():
            print(f"🚀 [OK] Đã xác nhận trên ThingsBoard: {moisture_val}%")
        else:
            print("❗ Đang gửi...")
            
        time.sleep(3) # Đợi 3 giây gửi lần tiếp theo

except KeyboardInterrupt:
    print("\n🛑 Dừng chương trình.")
    client.loop_stop()
    client.disconnect()
except Exception as e:
    print(f"⚠️ Lỗi: {e}")