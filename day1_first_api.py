import os
from dotenv import load_dotenv
from openai import OpenAI
# Load environment variables from .env file
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# try:
#     models = client.models.list()
#     print("Model count:", len(models.data))
#     for model in models.data:
#         print("Model ID:", model.id)
# except Exception as e:
#     print("An error occurred:", str(e))

response = client.responses.create(
    model="gpt-4.1-mini",
    input="give me a sentence explaining of structured prompting"    
)
print(response.output_text)