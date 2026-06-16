import customtkinter as ctk
from openai import OpenAI

# ==========================
# LM STUDIO
# ==========================

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)


MODEL_NAME = "qwen2.5-vl-3b-instruct"

# ==========================
# GIAO DIỆN
# ==========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("AI Chat Offline")
app.geometry("950x700")

chatbox = ctk.CTkTextbox(
    app,
    font=("Arial", 14)
)

chatbox.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

entry = ctk.CTkEntry(
    app,
    font=("Arial", 14)
)

entry.pack(
    fill="x",
    padx=10,
    pady=5
)

# ==========================
# MEMORY
# ==========================

conversation = [

{
"role":"system",
"content":"""
Bạn là một trợ lý AI thông minh.

QUY TẮC:

- Luôn trả lời bằng tiếng Việt.

- Bạn hiểu được tiếng Việt, tiếng Anh, tiếng Trung.

- Nếu người dùng nhập tiếng Anh hoặc tiếng Trung,
hãy hiểu ý nghĩa rồi trả lời bằng tiếng Việt.

- Không cần dịch từng chữ.

- Không tự giới thiệu.

- Không tự đặt tên cho bản thân.

- Không bịa thông tin.

- Nếu không chắc chắn hãy nói:
'Tôi không chắc về thông tin này.'

- Hãy trả lời giống ChatGPT.
"""
}

]

# ==========================
# SEND
# ==========================

def send():

    question = entry.get().strip()

    if question == "":
        return

    chatbox.insert(
        "end",
        f"\n👤 Bạn:\n{question}\n\n"
    )

    conversation.append(
        {
            "role":"user",
            "content":question
        }
    )

    try:

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=conversation,
            temperature=0.1
        )

        answer = response.choices[0].message.content

    except Exception as e:

        answer = str(e)

    conversation.append(
        {
            "role":"assistant",
            "content":answer
        }
    )

    chatbox.insert(
        "end",
        f"🤖 AI:\n{answer}\n\n"
    )

    chatbox.see("end")

    entry.delete(
        0,
        "end"
    )

# ==========================
# ENTER
# ==========================

def press_enter(event):
    send()

entry.bind(
    "<Return>",
    press_enter
)

# ==========================
# BUTTON
# ==========================

button = ctk.CTkButton(
    app,
    text="Gửi",
    command=send
)

button.pack(
    pady=10
)

# ==========================
# WELCOME
# ==========================

chatbox.insert(
    "end",
    "🤖 AI:\nXin chào! Mình đã sẵn sàng.\n\n"
)

app.mainloop()