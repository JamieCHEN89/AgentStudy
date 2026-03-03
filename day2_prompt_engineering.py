import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
import json

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

prompt = """
Extract information from the text below.

text:
The telephone number of John Doe is 123-456-7890 and his email address is test@qq.com.

Just return the telephone number and email address in JSON format without any explanation.
{
    "name":"",
    "telephone":"",
    "email":""
}
"""

response = client.responses.create(
    model="gpt-4.1-mini",   
    input=prompt,
    text={"format":{"type":"json_object"}}
)

print(response.output_text)

data = json.loads(response.output_text)
print("Name:", data["name"])