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

def chat(messages, system_prompt = None, temperature = None):
    parameters = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if (system_prompt):
        parameters["system"] = system_prompt
    if (temperature):
        parameters["temperature"] = temperature
        
    response = client.messages.create(**parameters)
    return response.content[0].text

messages = []
system_prompt = ""
temperature = 1.0

add_user_message(messages, "Generate 1 Sentence movie idea")
answer = chat(messages, system_prompt, temperature)
add_assistant_message(messages, answer)
print("Assistant> ", answer)

