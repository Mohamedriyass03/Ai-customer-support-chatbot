import sys
import os

# Append the base directory
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)

try:
    from database.db_connection import init_db, log_chat, get_history
    print("Imports successful")
    init_db()
    print("Database initialized")
    log_chat("Test message", "Test response")
    print("Log chat successful")
    history = get_history()
    print(f"History count: {len(history)}")
except Exception as e:
    print(f"Error: {e}")
