import os
from dotenv import load_dotenv
from openai import OpenAI
from hawk import HAWK, DEFAULT_BASE_URL


load_dotenv()
    
session_id = HAWK().get({"account": os.getenv("ACCOUNT"), "password": os.getenv("PASSWORD")})

client = OpenAI(
    api_key="not-used",
    base_url=f"{DEFAULT_BASE_URL}/stream-api.php",
    default_headers={
        "Cookie": f"PHPSESSID={session_id}"
    },
)

response = client.chat.completions.create(
    model="gpt-5.2",
    stream=False,
    messages=[
        {"role": "system", "content": "You are a professional coder and prepared to write and analyse code."},
        {"role": "user", "content": "How are you doing?"}
    ]
)

print(response.choices[0].message.content)