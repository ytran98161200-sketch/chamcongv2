from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

response = client.chat.completions.create(
    model="phi-4-mini",
    messages=[
        {
            "role": "user",
            "content": "Xin chào!"
        }
    ]
)

print(response.choices[0].message.content)