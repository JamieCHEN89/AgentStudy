import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel


load_dotenv()

client=OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

class Person(BaseModel):
    name: str
    telephone: str
    date: str

class People(BaseModel):
    people: List[Person]

prompt = """LiSi bought the products on 2024--3-12. His telephone number is 123-456-7890.ZhangSan bought the products on 2024--3-13. His telephone number is 123-456-7891.

return JSON:
{"people":[
    {"name":"","telephone":"","date":""}
]}"""

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role":"user","content":prompt}],
    response_format={"type":"json_object"}
)

raw_json = response.choices[0].message.content

data = json.loads(raw_json)
people = People(**data)
print(people)