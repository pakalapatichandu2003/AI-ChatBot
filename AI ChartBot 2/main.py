import os
import tkinter as tk
from tkinter import messagebox
from openai import OpenAI

# Initialize OpenAI client (make sure your API key is set in env variable)
client = OpenAI(api_key=os.getenv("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"))

# Store last AI reply for copy feature
last_reply = ""

def send_message():
    global last_reply
    user_text = input_box.get("1.0", tk.END).strip()
    if not user_text:
        return
    
    chat_box.insert(tk.END, "You: " + user_text + "\n")
    input_box.delete("1.0", tk.END)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": user_text}
            ]
        )
        reply = response.choices[0].message.content
        last_reply = reply
        chat_box.insert(tk.END, "AI: " + reply + "\n\n")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def stop_input():
    """Clear input box (stop current typing)."""
    input_box.delete("1.0", tk.END)

def copy_last_reply():
    """Copy last AI reply to clipboard."""
    if last_reply:
        root.clipboard_clear()
        root.clipboard_append(last_reply)
        root.update()
        messagebox.showinfo("Copied", "Last AI reply copied to clipboard!")
    else:
        messagebox.showwarning("No Reply", "No AI reply to copy yet.")

def print_conversation():
    """Print conversation in terminal."""
    conversation = chat_box.get("1.0", tk.END).strip()
    print("\n--- Conversation ---\n")
    print(conversation)
    print("\n--------------------\n")
    messagebox.showinfo("Printed", "Conversation printed to terminal.")

# Create main window
root = tk.Tk()
root.title("AI Chatbot")
root.geometry("600x500")

# Chat display
chat_box = tk.Text(root, wrap="word", width=70, height=20, state="normal")
chat_box.pack(padx=10, pady=10)

# Input area
input_box = tk.Text(root, wrap="word", height=3, width=50)
input_box.pack(padx=10, pady=5)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

send_button = tk.Button(button_frame, text="Send", command=send_message, width=10, bg="#4CAF50", fg="white")
send_button.grid(row=0, column=0, padx=5)

stop_button = tk.Button(button_frame, text="Stop", command=stop_input, width=10, bg="#f44336", fg="white")
stop_button.grid(row=0, column=1, padx=5)

copy_button = tk.Button(button_frame, text="Copy Reply", command=copy_last_reply, width=12, bg="#2196F3", fg="white")
copy_button.grid(row=0, column=2, padx=5)

print_button = tk.Button(button_frame, text="Print Chat", command=print_conversation, width=12, bg="#9C27B0", fg="white")
print_button.grid(row=0, column=3, padx=5)

root.mainloop()
