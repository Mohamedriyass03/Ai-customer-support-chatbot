import sqlite3
import requests
import sys
import os
from dotenv import load_dotenv

# Load .env from the project root
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'))

def check_model():
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model', 'data.pth')
    print("\nChecking ML Model...")
    if os.path.exists(model_path):
        size_kb = os.path.getsize(model_path) / 1024
        print(f"[SUCCESS] Trained model found: model/data.pth ({size_kb:.1f} KB)")
        return True
    else:
        print("[WARNING] model/data.pth not found.")
        print("[TIP]     Run 'python model/train.py' to train the model.")
        return False

def check_db():
    print("\nChecking Database Connection...")
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'chatbot.db')
    try:
        connection = sqlite3.connect(db_path)
        print(f"[SUCCESS] Connected to SQLite: {db_path}")
        cursor = connection.cursor()
        
        # Check if table exists
        cursor.execute("SELECT count(name) FROM sqlite_master WHERE type='table' AND name='chat_history'")
        if cursor.fetchone()[0] == 1:
            cursor.execute("SELECT COUNT(*) FROM chat_history")
            count = cursor.fetchone()[0]
            print(f"[INFO]    Total chat logs in DB: {count}")
        else:
            print(f"[INFO]    Table 'chat_history' not created yet. It will be created when backend starts.")
            
        connection.close()
        return True
    except sqlite3.Error as e:
        print(f"[ERROR] Database error: {e}")
        return False

def check_backend():
    print("\nChecking Backend Status...")
    try:
        response = requests.get("http://127.0.0.1:5000/", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("[SUCCESS] Backend is ONLINE at http://127.0.0.1:5000")
            print(f"[INFO]    Server says: {data.get('message', 'OK')}")
            return True
        else:
            print(f"[WARNING] Backend responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("[ERROR] Could not connect to backend — server is not running.")
        print("[TIP]   Run 'python backend/app.py' in a separate terminal.")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("  NexaBot — Environment Health Check")
    print("=" * 50)

    model_ok   = check_model()
    db_ok      = check_db()
    backend_ok = check_backend()

    print("\n" + "=" * 50)
    if model_ok and db_ok and backend_ok:
        print("  [ALL CLEAR] Project is fully operational!")
    elif model_ok and backend_ok:
        print("  [PARTIAL] Backend + Model OK, but DB is offline.")
        print("     The chatbot will work but chat logs won't be saved.")
    else:
        print("  [WARNING] Some components are not ready. See errors above.")
    print("=" * 50)
