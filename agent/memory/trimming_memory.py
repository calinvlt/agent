from agent.memory.memory import Memory


class TrimmingMemory(Memory):
    def add(self, role: str, content: str, tool_call: dict | None = None, **kwargs):
        super().add(role, content, tool_call, **kwargs)

        system = [
            message for message in self.messages if message["role"] == "system"
        ]
        turns = [
            message for message in self.messages if message["role"] != "system"
        ]

        self.messages = system + turns[-5:]  # Keep the last 5 turns