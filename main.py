import tkinter as tk

# Function to send message
def send_message():
    message = message_entry.get()

    if message.strip() == "":
        return

    chat_box.insert(tk.END, "You: " + message + "\n")
    chat_box.insert(tk.END, "Bot: Message Received!\n\n")

    with open("output.txt", "a") as file:
        file.write("You: " + message + "\n")
        file.write("Bot: Message Received!\n\n")

    message_entry.delete(0, tk.END)

# Create Window
root = tk.Tk()
root.title("Simple Chat Application")
root.geometry("500x500")

# Heading
title = tk.Label(root, text="Simple Chat Application", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Chat Box
chat_box = tk.Text(root, height=18, width=55)
chat_box.pack(pady=10)

# Message Entry
message_entry = tk.Entry(root, width=40)
message_entry.pack(side=tk.LEFT, padx=10, pady=10)

# Send Button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.LEFT)

# Run Application
root.mainloop()