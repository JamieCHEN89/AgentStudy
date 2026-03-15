import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel


load_dotenv()

client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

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

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    text={"format":{"type":"json_object"}}
)

data = json.loads(response.output_text)
people = People(**data)
print(people)