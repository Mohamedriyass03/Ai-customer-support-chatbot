import sys
import os

# Append the base directory so we can import model
sys.path.append(os.getcwd())

from model.chat import get_chat_response

test_keywords = ["returns", "delivery", "payments", "support"]

print("--- Testing Chatbot Keyword Recognition ---")
for kw in test_keywords:
    response = get_chat_response(kw)
    print(f"User: {kw}")
    print(f"Bot: {response}")
    print("-" * 40)
