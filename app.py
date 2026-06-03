from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

print("=" * 40)
print("CHỌN MÔN HỌC")
print("=" * 40)

print("""
1. Python
2. AI Engineer
3. Cấu trúc dữ liệu và giải thuật
4. English
""")

choice = input("Chọn môn học: ")

if choice == "1":
    subject = "Python"
elif choice == "2":
    subject = "Ai Engineer"
elif choice == "3":
    subject = "Cấu trúc dữ liệu và giải thuật"
elif choice == "4":
    subject = "English"
else:
    subject = "General Learning"

#Lời nhắc

conversation = [{
    "role":"system",
    "content":f"""
Bạn là gia sư chuyên về {subject}

Yêu cầu:
- Giải thích dễ hiểu
- Trả lời bằng tiếng Việt
- Cho ví dụ thực tế
- Cuối cùng đưa ra một bài tập nhỏ
"""
}]

#Vòng lặp chat

while True:
    question = input("Bạn muốn hỏi gì?\n")
    if question.lower() == "exit":
        print("Tạm biệt!!!")
        break

    conversation.append({
        "role":"user",
        "content":question
    })

    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages= conversation,
        temperature=0.3
    )

    answer = response.choices[0].message.content

    conversation.append({
        "role":"assistant",
        "content":answer
    })

    print("\nAI: ", answer)
