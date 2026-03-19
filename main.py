from utils.llm_client import stream_chat
while True:
    question = input("\nYou:")
    message = [
        {"role": "user", "content": question}
    ]
    answer = stream_chat(message)
    print("\nAI:", answer)