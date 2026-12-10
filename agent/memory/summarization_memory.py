from agent.llm import LLM
from agent.memory.memory import Memory


class SummarizationMemory(Memory):
    def __init__(self, llm: LLM):
        super().__init__()
        self.llm = llm
    def add(self, role: str, content: str, **kwargs):
        super().add(role, content, **kwargs)

        if role == "assistant":
            summary = ""
            conversation = ""
            for message in self.messages:
                if message["role"] == "system":
                    summary = message["content"]
                else:
                    conversation += f"{message['role']}: {message['content']}\n"
            prompt = f"""Update the summary with the new conversation.
 
Summary: {summary}
 
Conversation:
{conversation}
Output the updated summary only."""
            response = self.llm.generate([{"role": "user", "content": prompt}])
            self.messages = [{"role": "system", "content": response.content}]