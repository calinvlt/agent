import json

from agent.agent import Agent
from agent.llm import LLM
from agent.memory.memory import Memory
from agent.memory.summarization_memory import SummarizationMemory
from agent.memory.trimming_memory import TrimmingMemory

llm = LLM(model="gemma4:e4b")
memory = SummarizationMemory(llm=llm)
agent = Agent(llm=llm, memory=memory)

response = agent.run("Hi, my name is Sarah. Why are flamingos pink?")

print(json.dumps(memory.get_messages(), indent=2))

