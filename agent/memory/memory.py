class Memory:
    """A simple memory class to store and retrieve information"""

    def __init__(self):
        self.messages = []

    def add(self, role: str, content: str, tool_call: dict | None = None, **kwargs):
        message = {"role": role, "content": content}

        if tool_call:
            message["tool_call"] = tool_call

        self.messages.append(message)

    def get_messages(self) -> list[dict]:
        return self.messages