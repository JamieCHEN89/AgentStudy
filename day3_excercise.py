import os
import json
from openai import OpenAI
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel

load_dotenv()

client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class User(BaseModel):
    name: str
    email: str

class Users(BaseModel):
    people: List[User]


prompt = """Extract information from the following text and return in JSON format:
Alice email is a@gmail.com.

"""

response = client.responses.create(
    model="gpt-3.5-turbo",
    input=prompt,
    text={"format":{"type":"json_object"}}
)
data = json.loads(response.output_text)
people = Users(**data)
print(people)
