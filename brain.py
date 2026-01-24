from openai import OpenAI
from memory import remember, recall
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def think(prompt):
    remember("user", prompt)

    messages = [
        {"role": "system", "content": "You are Jarvis, an intelligent AI assistant."}
    ] + recall()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    reply = response.choices[0].message.content
    remember("assistant", reply)
    return reply
