import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
import json




client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
prompt = """LiSi bought the products on 2024--3-12. His telephone number is 123-456-7890.ZhangSan bought the products on 2024--3-13. His telephone number is 123-456-7891.
Just return the name, telephone number and date in JSON format without any explanation.
{"people":[
    {"name":"","telephone":"","date":""}
]}"""
response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    text={"format":{"type":"json_object"}}
)

data = json.loads(response.output_text)

print(data)