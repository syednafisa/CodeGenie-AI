def save_chat(user, response):
    with open("logs/chats.txt","a") as f:
        f.write(f"User: {user}\n")
        f.write(f"AI: {response}\n\n")