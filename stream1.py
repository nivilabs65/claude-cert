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

def stream_chat(messages, system_prompt = None, temperature = None):
    parameters = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if (system_prompt):
        parameters["system"] = system_prompt
    if (temperature):
        parameters["temperature"] = temperature
        
    with client.messages.stream(**parameters) as stream:
        for text in stream.text_stream:
            yield text

messages = []
system_prompt = ""

add_user_message(messages, "Generate 1 Sentence description of a fake database")
for chunk in stream_chat(messages, system_prompt):
    print(chunk, end="", flush=True)