import config

memory = []

def remember(role, content):
    memory.append({"role": role, "content": content})
    if len(memory) > config.MAX_MEMORY:
        memory.pop(0)

def recall():
    return memory
