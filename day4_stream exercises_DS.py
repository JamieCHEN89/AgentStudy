import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

while True:
    question = input("\nYou:")
    response = client.chat.completions.create(
        model= "deepseek-chat",
        messages=[{"role":"user","content":question}],
        stream=True
     )
    print("AI:", end=" ")# by using end="", print "AI:" without newline and space, so that the answer can be printed in the same line
    for chunk in response:
        content=chunk.choices[0].delta.content

        if content:
            print(content, end="",flush=True)# by using end="", print the content without newline and space, so that the answer can be printed in the same line. flush=True is used to ensure that the output is printed immediately without buffering.

    print()# print a newline after the answer is printed, so that the next question can be printed in a new line.