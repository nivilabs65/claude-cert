from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-6"


def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, system_prompt = None):
    parameters = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if (system_prompt):
        parameters["system"] = system_prompt
        
    response = client.messages.create(**parameters)
    return response.content[0].text

messages = []

system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""

print("Welcome to the chat! Type '/exit' to quit.")
while True:
    user_input = input("user> ")
    if user_input.lower() == '/exit':
        break
    add_user_message(messages, user_input)
    answer = chat(messages, system_prompt)
    add_assistant_message(messages, answer)
    print("Assistant> ", answer)

