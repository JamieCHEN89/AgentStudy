import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel


load_dotenv()

client=OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role":"user","content":"Tell me a short joke."}],
    stream=True
)

for chunk in response:
    content=chunk.choices[0].delta.content

    if content:
        print(content, end="",flush=True)