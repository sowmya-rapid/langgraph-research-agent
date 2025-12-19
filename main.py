import os
import uuid
from datetime import datetime
from agent.graph import build_graph
from agent.tools import stream_llm

# Setup
graph = build_graph()
SESSION_ID = str(uuid.uuid4())
LOG_DIR = "chat_logs"
os.makedirs(LOG_DIR, exist_ok=True)
log_file_path = os.path.join(LOG_DIR, f"chat_{SESSION_ID}.txt")

def log_to_file(role, text):
    timestamp = datetime.now().strftime("%H:%M:%S")
    with open(log_file_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {role}: {text}\n\n")

print(f" Agent Started.")
print("Type 'stop' to quit.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == "stop":
        print("Chat ended.")
        break
    if not user_input:
        continue

    # Log User Input
    log_to_file("USER", user_input)

    # Run the Multi-Step Graph
    inputs = {"user_message": user_input, "session_id": SESSION_ID}
    result = graph.invoke(inputs)

    # 3. Stream Final Answer
    print("Bot: ", end="", flush=True)
    full_reply = ""
    for token in stream_llm(result["prompt"]):
        print(token, end="", flush=True)
        full_reply += token
    print("\n")

    # 4. Log Bot Reply
    log_to_file("BOT", full_reply)